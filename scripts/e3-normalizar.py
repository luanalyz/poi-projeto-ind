#!/usr/bin/env python3
"""E3: normaliza as saídas do GLITCH e do Checkov num CSV único de alertas.

Entradas: results/raw/e3-glitch/*.{csv,stderr}, results/raw/e3-checkov/*.json.gz,
          results/e3/snapshots.csv (repos usados), results/e3/rotulos-tipo.csv (tipo do repo).
Saídas:
  results/e3/alertas.csv       um alerta por linha (as duas ferramentas)
  results/e3/falhas-parse.csv  arquivos .tf que cada ferramenta não conseguiu analisar (parse ou erro na análise)
  results/e3/arquivos-tf.csv   contagem de .tf por repo e pasta (exemplo/teste/outro), base dos denominadores

Colunas de alertas.csv:
  id, repo, provedor, tipo_repo, tipo_revisado, ferramenta, regra, nome_regra, arquivo, linha, linha_fim,
  recurso, pasta_exemplo_teste, descricao, codigo
  - GLITCH: regra = código sec_* ; linha = linha reportada (linha_fim vazia); recurso/descrição/código vêm
    do CSV do GLITCH, que não usa aspas: o parser separa por posição (caminho, linha, regra, resto) e a
    divisão descrição/código do resto é heurística (só para leitura; o trecho da validação vem do arquivo).
  - Checkov: só failed_checks; linha/linha_fim = file_line_range do recurso.
  - pasta_exemplo_teste: 'teste' se algum diretório do caminho é test/tests/testdata/fixtures/golden_test/e2e…;
    senão 'exemplo' se algum é example(s)/sample(s)/demo(s); senão vazio. Só diretórios (não o nome do arquivo).
Uso: python3 scripts/e3-normalizar.py   (da raiz do projeto)
"""
import csv
import gzip
import json
import os
import re
import subprocess
from collections import Counter

RAW_G = 'results/raw/e3-glitch'
RAW_C = 'results/raw/e3-checkov'
TESTE = re.compile(r'^(tests?|testdata|test[-_]?fixtures?|fixtures?|golden[-_]?tests?|e2e|testing|spec)$', re.I)
EXEMPLO = re.compile(r'^(examples?|samples?|demos?)$', re.I)
G_LINE = re.compile(r'^repo/(?P<arquivo>.+?),(?P<linha>-?\d+),(?P<regra>sec_[a-z_]+),(?P<resto>.*)$')
# Arquivos que o GLITCH não analisou: erro de parse ("Could not parse file") ou exceção durante a
# análise ("Unknown Error", capturada no __main__ do GLITCH). Nos dois casos o arquivo sai sem alertas.
G_FAIL = re.compile(r'(Could not parse file|Unknown Error): repo/(\S+?\.tf)\b')
G_EXC = re.compile(r'^([A-Za-z_.]+(?:Error|Exception)): ?(.*)$')


def pasta(arquivo):
    dirs = arquivo.split('/')[:-1]
    if any(TESTE.match(d) for d in dirs):
        return 'teste'
    if any(EXEMPLO.match(d) for d in dirs):
        return 'exemplo'
    return ''


def split_resto(resto):
    """Separa descrição e código do resto do CSV do GLITCH (heurística; ver docstring)."""
    if resto.startswith('-,'):
        return '-', resto[2:]
    for rx in (r'^(Suggestion:.*?\.),(.*)$',          # sugestão de atributo obrigatório
               r'^(.*? - .*?\(CWE-[^)]*\)\.?),(.*)$'):  # descrição genérica do smell ("Nome - texto (CWE-n)")
        m = re.match(rx, resto)
        if m:
            return m.group(1), m.group(2)
    return '', resto


def main():
    snaps = [r for r in csv.DictReader(open('results/e3/snapshots.csv')) if r['status'] == 'usado']
    tipos = {r['repo']: (r['tipo'], r['revisado']) for r in csv.DictReader(open('results/e3/rotulos-tipo.csv'))}
    alertas, falhas, arqs = [], [], []
    for s in snaps:
        repo, prov = s['repo'], s['provedor']
        n = repo.replace('/', '__')
        tipo, rev = tipos.get(repo, ('', ''))
        base = dict(repo=repo, provedor=prov, tipo_repo=tipo, tipo_revisado=rev)

        # inventário de .tf no snapshot (denominador; pasta exemplo/teste)
        d = os.path.join('data/repos', n)
        tf = [f for f in subprocess.run(['git', '-C', d, 'ls-tree', '-r', '--name-only', 'HEAD'],
                                        capture_output=True, text=True, check=True).stdout.splitlines()
              if f.endswith('.tf')]
        c = Counter(pasta(f) or 'outro' for f in tf)
        arqs.append({**base, 'n_tf': len(tf), 'n_tf_teste': c['teste'], 'n_tf_exemplo': c['exemplo'],
                     'n_tf_outro': c['outro']})

        # GLITCH
        for line in open(os.path.join(RAW_G, n + '.csv'), encoding='utf-8', errors='replace'):
            line = line.rstrip('\n')
            if line.startswith('+') or line.startswith('|'):
                break  # tabela de estatísticas no fim da saída
            m = G_LINE.match(line)
            if not m:
                continue  # cabeçalho
            desc, code = split_resto(m.group('resto'))
            arq = m.group('arquivo')
            alertas.append({**base, 'ferramenta': 'glitch', 'regra': m.group('regra'), 'nome_regra': '',
                            'arquivo': arq, 'linha': m.group('linha'), 'linha_fim': '',
                            'recurso': '', 'pasta_exemplo_teste': pasta(arq), 'descricao': desc, 'codigo': code})
        err = open(os.path.join(RAW_G, n + '.stderr'), errors='replace').read().replace('\r', '\n')
        atual = None
        for ln in err.splitlines():
            m = G_FAIL.search(ln)
            if m:
                atual = {**base, 'ferramenta': 'glitch', 'arquivo': m.group(2), 'pasta_exemplo_teste': pasta(m.group(2)),
                         'tipo_falha': 'parse' if m.group(1).startswith('Could') else 'erro_analise', 'causa': ''}
                falhas.append(atual)
                continue
            e = G_EXC.match(ln.strip())
            if atual is not None and e and not atual['causa'] and not e.group(1).startswith('lark.exceptions.VisitError'):
                atual['causa'] = (e.group(1) + ': ' + e.group(2))[:150]

        # Checkov
        data = json.load(gzip.open(os.path.join(RAW_C, n + '.json.gz')))
        for blk in (data if isinstance(data, list) else [data]):
            res = blk.get('results', {})
            for fc in res.get('failed_checks', []):
                arq = fc['file_path'].lstrip('/')
                ini, fim = fc.get('file_line_range') or ['', '']
                alertas.append({**base, 'ferramenta': 'checkov', 'regra': fc['check_id'],
                                'nome_regra': fc.get('check_name', ''), 'arquivo': arq, 'linha': ini,
                                'linha_fim': fim, 'recurso': fc.get('resource', ''),
                                'pasta_exemplo_teste': pasta(arq), 'descricao': '', 'codigo': ''})
            for pe in res.get('parsing_errors', []) or []:
                arq = str(pe).lstrip('/')
                falhas.append({**base, 'ferramenta': 'checkov', 'arquivo': arq, 'pasta_exemplo_teste': pasta(arq),
                               'tipo_falha': 'parse', 'causa': ''})

    for i, a in enumerate(alertas, 1):
        a['id'] = i
    campos = ['id', 'repo', 'provedor', 'tipo_repo', 'tipo_revisado', 'ferramenta', 'regra', 'nome_regra',
              'arquivo', 'linha', 'linha_fim', 'recurso', 'pasta_exemplo_teste', 'descricao', 'codigo']
    for path, rows, fields in [
            ('results/e3/alertas.csv', alertas, campos),
            ('results/e3/falhas-parse.csv', falhas,
             ['repo', 'provedor', 'tipo_repo', 'tipo_revisado', 'ferramenta', 'arquivo', 'pasta_exemplo_teste',
              'tipo_falha', 'causa']),
            ('results/e3/arquivos-tf.csv', arqs,
             ['repo', 'provedor', 'tipo_repo', 'tipo_revisado', 'n_tf', 'n_tf_teste', 'n_tf_exemplo', 'n_tf_outro'])]:
        with open(path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)

    cnt = Counter(a['ferramenta'] for a in alertas)
    print(f"alertas: {dict(cnt)}  falhas: {dict(Counter((f['ferramenta'], f['tipo_falha']) for f in falhas))}  "
          f".tf: {sum(a['n_tf'] for a in arqs)}")
    dup = Counter((a['ferramenta'], a['repo'], a['arquivo'], a['linha'], a['regra']) for a in alertas)
    print('alertas duplicados (mesma ferramenta/repo/arquivo/linha/regra):', sum(v - 1 for v in dup.values() if v > 1))


if __name__ == '__main__':
    main()
