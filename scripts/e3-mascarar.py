#!/usr/bin/env python3
"""E3: mascara valores literais de segredos/senhas nos arquivos versionados.

Os repos analisados têm credenciais hard-coded (algumas com cara de reais). Elas são públicas na origem,
mas não queremos redistribuí-las. Máscara: 2 primeiros caracteres + '…(<tamanho>)'; string vazia fica vazia.

Valores = literais à direita de '=' ou ':' no código dos alertas do GLITCH de sec_hard_secr, sec_hard_pass, sec_empty_pass.
  - Na linha do próprio alerta (código do alerta, linha '>>' do trecho, linha do CSV bruto do GLITCH):
    mascara qualquer tamanho.
  - No resto (alertas.csv, validacao-glitch.*, CSVs brutos do GLITCH, JSONs do Checkov): só valores com
    >= MIN_GLOBAL caracteres e que não tenham cara de identificador snake_case (ex.: aws_efs_file_system,
    falso positivo do GLITCH), para não corromper palavras comuns ("admin" em alertas de def_admin) nem
    nomes de recurso em outros arquivos.
Originais sem máscara: copiados uma vez para data/sem-mascara/ (fora do git) antes da 1ª alteração.

Ordem do pipeline: e3-normalizar.py → e3-amostra-validacao.py → e3-mascarar.py.
Uso: python3 scripts/e3-mascarar.py   (da raiz do projeto; idempotente)
"""
import csv
import glob
import gzip
import io
import os
import re
import shutil

SMELLS = {'sec_hard_secr', 'sec_hard_pass', 'sec_empty_pass'}
MIN_GLOBAL = 8
LIT = re.compile(r'"([^"]*)"|\'([^\']*)\'')
VALOR = re.compile(r'[=:]\s*(?:"([^"]*)"|\'([^\']*)\')')   # literal à direita de = ou :
IDENT = re.compile(r'^[a-z][a-z0-9_]*$')  # cara de identificador (ex.: aws_efs_file_system): fora do global
BACKUP = 'data/sem-mascara'


def mask(v):
    return v if v == '' or '…(' in v else f'{v[:2]}…({len(v)})'


def mask_line(line):
    """Mascara só os literais que são VALOR (à direita de = ou :), não chaves."""
    def sub(m):
        if m.group(1) is not None:
            return m.group(0).replace(f'"{m.group(1)}"', f'"{mask(m.group(1))}"')
        return m.group(0).replace(f"'{m.group(2)}'", f"'{mask(m.group(2))}'")
    return VALOR.sub(sub, line)


def backup(path):
    dst = os.path.join(BACKUP, path)
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(path, dst)


def write_if_changed(path, new, old, gz=False):
    if new == old:
        return False
    backup(path)
    if gz:
        with gzip.open(path, 'wt', encoding='utf-8', compresslevel=9) as f:
            f.write(new)
    else:
        open(path, 'w', encoding='utf-8').write(new)
    return True


def main():
    alertas = list(csv.DictReader(open('results/e3/alertas.csv', encoding='utf-8')))
    alvo = [a for a in alertas if a['ferramenta'] == 'glitch' and a['regra'] in SMELLS]
    # Fontes dos valores (sem máscara): o alertas.csv original guardado em data/sem-mascara/ (se o atual já
    # estiver mascarado) e as linhas '>>' da validação, que é regerada a partir dos arquivos do snapshot.
    codigos = [a['codigo'] for a in alvo]
    orig = os.path.join(BACKUP, 'results/e3/alertas.csv')
    if os.path.exists(orig):
        codigos += [a['codigo'] for a in csv.DictReader(open(orig, encoding='utf-8'))
                    if a['ferramenta'] == 'glitch' and a['regra'] in SMELLS]
    if os.path.exists('results/e3/validacao-glitch.csv'):
        for r in csv.DictReader(open('results/e3/validacao-glitch.csv', encoding='utf-8')):
            if r['smell'] in SMELLS:
                codigos += [r['codigo_glitch']] + [l for l in r['trecho'].split('\n') if l.startswith('>>')]
    valores = set()
    for c in codigos:
        for m in VALOR.finditer(c):
            v = m.group(1) if m.group(1) is not None else m.group(2)
            if v and '…(' not in v:
                valores.add(v)
    globais = sorted((v for v in valores if len(v) >= MIN_GLOBAL and not IDENT.match(v)), key=len, reverse=True)

    def mask_global(text):
        for v in globais:
            text = text.replace(v, mask(v))
        return text

    alterados = []
    # alertas.csv: código dos alertas-alvo + global
    ids = {a['id'] for a in alvo}
    for a in alertas:
        if a['id'] in ids:
            a['codigo'] = mask_line(a['codigo'])
        a['codigo'] = mask_global(a['codigo'])
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(alertas[0].keys()), lineterminator='\r\n')
    w.writeheader()
    w.writerows(alertas)
    old = open('results/e3/alertas.csv', encoding='utf-8', newline='').read()
    if write_if_changed('results/e3/alertas.csv', buf.getvalue(), old):
        alterados.append('results/e3/alertas.csv')

    # validação (csv + md): linha '>>' e código dos alertas-alvo + global
    for path in ['results/e3/validacao-glitch.csv', 'results/e3/validacao-glitch.md']:
        if not os.path.exists(path):
            continue
        old = open(path, encoding='utf-8', newline='').read()
        if path.endswith('.csv'):
            rows = list(csv.DictReader(io.StringIO(old)))
            for r in rows:
                if r['smell'] in SMELLS:
                    r['codigo_glitch'] = mask_line(r['codigo_glitch'])
                    r['trecho'] = '\n'.join(mask_line(l) if l.startswith('>>') else l for l in r['trecho'].split('\n'))
                for k in ('codigo_glitch', 'trecho'):
                    r[k] = mask_global(r[k])
            buf = io.StringIO()
            w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator='\r\n')
            w.writeheader()
            w.writerows(rows)
            new = buf.getvalue()
        else:
            out, alvo_md = [], False
            for l in old.split('\n'):
                if l.startswith('## '):
                    alvo_md = any(f'`{s}`' in l for s in SMELLS)
                if alvo_md and (l.startswith('>>') or l.startswith('GLITCH: ')):
                    l = mask_line(l)
                out.append(mask_global(l))
            new = '\n'.join(out)
        if write_if_changed(path, new, old):
            alterados.append(path)

    # CSVs brutos do GLITCH: linhas dos smells-alvo + global
    for path in sorted(glob.glob('results/raw/e3-glitch/*.csv')):
        old = open(path, encoding='utf-8', errors='replace', newline='').read()
        new = '\n'.join(mask_line(l) if re.search(r',(' + '|'.join(SMELLS) + r'),', l) else l
                        for l in old.split('\n'))
        if write_if_changed(path, mask_global(new), old):
            alterados.append(path)

    # JSONs do Checkov: só global
    for path in sorted(glob.glob('results/raw/e3-checkov/*.json.gz')):
        old = gzip.open(path, 'rt', encoding='utf-8').read()
        if write_if_changed(path, mask_global(old), old, gz=True):
            alterados.append(path)

    # verificação final: nenhum valor global pode sobrar nos arquivos versionados
    restos = []
    for path in (['results/e3/alertas.csv', 'results/e3/validacao-glitch.csv', 'results/e3/validacao-glitch.md']
                 + glob.glob('results/raw/e3-glitch/*.csv') + glob.glob('results/raw/e3-checkov/*.json.gz')):
        if not os.path.exists(path):
            continue
        txt = gzip.open(path, 'rt', encoding='utf-8').read() if path.endswith('.gz') else \
            open(path, encoding='utf-8', errors='replace').read()
        restos += [path for v in globais if v in txt]
    if restos:
        raise SystemExit(f'ERRO: valores sem máscara em: {sorted(set(restos))}')

    print(f'valores: {len(valores)} (>= {MIN_GLOBAL} chars, mascarados em todo lugar: {len(globais)})')
    print('arquivos alterados:', *alterados, sep='\n  ')


if __name__ == '__main__':
    main()
