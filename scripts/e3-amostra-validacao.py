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
SMELLS_ARTIGO = ['sec_hard_secr', 'sec_hard_pass', 'sec_hard_user', 'sec_susp_comm', 'sec_https', 'sec_invalid_bind',
                 'sec_weak_crypt', 'sec_def_admin', 'sec_empty_pass', 'sec_integrity_policy']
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
          '(colunas `vp_fp` = VP|FP e `justificativa`). Este .md é só para leitura.', '']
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
