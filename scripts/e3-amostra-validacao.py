#!/usr/bin/env python3
"""E3: amostra de alertas do GLITCH para validação manual (VP/FP).

Só os smells que existem no artigo original do GLITCH (SMELLS_ARTIGO); os smells específicos de Terraform
ficam só na tabela de sobreposição. Até N=10 alertas por smell, sorteio simples com semente fixa (2205, de arXiv 2205.14371) sobre
results/e3/alertas.csv (todos os alertas do GLITCH, inclusive em pastas de exemplo/teste). Smells com até
10 alertas entram inteiros. A ordem final é embaralhada (com a mesma semente) para não rotular smell a smell.
O trecho de código vem do arquivo no snapshot (data/repos/), linhas L-3..L+6, com '>>' na linha do alerta.
De propósito NÃO inclui se o alerta coincide com o Checkov (evitar viés na rotulagem).

Saídas: results/e3/validacao-glitch.csv (colunas vp_fp e justificativa vazias, para a autora)
        results/e3/validacao-glitch.md  (mesmo conteúdo, para leitura com o código formatado)
Uso: python3 scripts/e3-amostra-validacao.py   (da raiz do projeto)
"""
import csv
import os
import random
from collections import defaultdict

SEED = 2205
# smells de segurança do artigo original (Saavedra; Ferreira, 2022) presentes na saída do GLITCH
# (sec_integrity_policy saiu: o smell do artigo é No integrity check = sec_no_int_check, com 0 alertas em Terraform)
SMELLS_ARTIGO = ['sec_hard_secr', 'sec_hard_pass', 'sec_hard_user', 'sec_susp_comm', 'sec_https', 'sec_invalid_bind',
                 'sec_weak_crypt', 'sec_def_admin', 'sec_empty_pass']

# Definições do artigo original (Saavedra; Ferreira, ASE 2022, arXiv 2205.14371, seção 2), transcritas de
# refs/glitch-arxiv-2205.14371.txt. O artigo tem um só smell "Hard-coded secret" (usuários e senhas incluídos);
# o GLITCH atual o divide em sec_hard_secr, sec_hard_pass e sec_hard_user.
DEFINICOES = [
    (['sec_def_admin'], 'Admin by default (CWE-250)',
     'This smell is the recurring pattern of specifying default users. The smell can violate the '
     '"principle of least privilege" property.'),
    (['sec_empty_pass'], 'Empty password (CWE-258)',
     'The smell is the recurring pattern of using a string of length zero for a password.'),
    (['sec_hard_secr', 'sec_hard_pass', 'sec_hard_user'], 'Hard-coded secret (CWE-259, CWE-798)',
     'This smell is the recurring pattern of revealing sensitive information, such as user name and passwords '
     'in IaC scripts.'),
    (['sec_invalid_bind'], 'Unrestricted IP Address (CWE-284)',
     'This smell is the recurring pattern of assigning the address 0.0.0.0 for a database server or a cloud '
     'service/instance. Binding to the address 0.0.0.0 may cause security concerns as this address can allow '
     'connections from every possible network.'),
    (['sec_susp_comm'], 'Suspicious comment (CWE-546)',
     'This smell is the recurring pattern of putting information in comments about the presence of defects, '
     'missing functionality, or weakness of the system (e.g., "TODO" and "FIXME").'),
    (['sec_https'], 'Use of HTTP without SSL/TLS (CWE-319)',
     'This smell is the recurring pattern of using HTTP without the Transport Layer Security (TLS) or Secure '
     'Sockets Layer (SSL). Such use makes the communication between two entities less secure.'),
    (['sec_weak_crypt'], 'Use of weak cryptography algorithms (CWE-326, CWE-327)',
     'This smell is the recurring pattern of using weak cryptography algorithms, namely, MD5 and SHA-1, '
     'for encryption purposes.'),
]
N = 10
ANTES, DEPOIS = 3, 6


def trecho(repo, arquivo, linha):
    path = os.path.join('data/repos', repo.replace('/', '__'), arquivo)
    linhas = open(path, encoding='utf-8', errors='replace').read().splitlines()
    ini, fim = max(1, linha - ANTES), min(len(linhas), linha + DEPOIS)
    return '\n'.join(f"{'>>' if i == linha else '  '}{i:5} | {linhas[i - 1]}" for i in range(ini, fim + 1))


def main():
    gl = [a for a in csv.DictReader(open('results/e3/alertas.csv')) if a['ferramenta'] == 'glitch']
    por_smell = defaultdict(list)
    for a in gl:
        if a['regra'] in SMELLS_ARTIGO:
            por_smell[a['regra']].append(a)
    rng = random.Random(SEED)
    amostra = []
    for s in sorted(por_smell):
        al = sorted(por_smell[s], key=lambda a: int(a['id']))
        amostra += al if len(al) <= N else rng.sample(al, N)
    rng.shuffle(amostra)

    rows = []
    for i, a in enumerate(amostra, 1):
        rows.append({
            'id_validacao': i, 'id_alerta': a['id'], 'smell': a['regra'], 'repo': a['repo'],
            'provedor': a['provedor'], 'tipo_repo': a['tipo_repo'], 'arquivo': a['arquivo'],
            'linha': a['linha'], 'pasta_exemplo_teste': a['pasta_exemplo_teste'],
            'descricao_glitch': a['descricao'], 'codigo_glitch': a['codigo'],
            'trecho': trecho(a['repo'], a['arquivo'], int(a['linha'])),
            'vp_fp': '', 'justificativa': ''})
    with open('results/e3/validacao-glitch.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    md = ['# E3 — validação manual dos alertas do GLITCH', '',
          f'{len(rows)} alertas (até {N} por smell, seed {SEED}). Rotular em `validacao-glitch.csv` '
          '(colunas `vp_fp` = VP|FP e `justificativa`). Este .md é só para leitura.', '',
          '## Critério: definições do artigo original do GLITCH', '',
          'Saavedra; Ferreira, ASE 2022 (arXiv 2205.14371), seção 2 (adaptadas de Rahman et al.). '
          'VP = o trecho é uma ocorrência do padrão descrito; FP = não é.', '',
          '| Smell(s) no GLITCH atual | Smell no artigo | Definição (texto do artigo) |', '|---|---|---|']
    for codigos, nome, texto in DEFINICOES:
        md.append(f"| {', '.join(f'`{c}`' for c in codigos)} | {nome} | {texto} |")
    md += ['', 'O artigo tem um só smell *Hard-coded secret* (usuários e senhas incluídos); o GLITCH atual o divide '
           'em `sec_hard_secr`, `sec_hard_pass` e `sec_hard_user`, e os três usam a mesma definição.', '',
           '---', '']
    for r in rows:
        md += [f"## {r['id_validacao']}. `{r['smell']}` — {r['repo']} : `{r['arquivo']}`:{r['linha']}",
               f"provedor {r['provedor']} · tipo {r['tipo_repo'] or '—'}"
               + (f" · pasta {r['pasta_exemplo_teste']}" if r['pasta_exemplo_teste'] else ''), '',
               f"GLITCH: {r['descricao_glitch']} · `{r['codigo_glitch']}`", '',
               '```hcl', r['trecho'], '```', '']
    open('results/e3/validacao-glitch.md', 'w').write('\n'.join(md))
    print(f'{len(rows)} alertas na amostra; smells: {len(por_smell)}; '
          f'completos (<= {N}): {sum(len(v) <= N for v in por_smell.values())}')


if __name__ == '__main__':
    main()
