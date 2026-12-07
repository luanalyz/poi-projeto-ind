#!/usr/bin/env python3
"""E2: contagem de detecções por smell, GLITCH do artigo × GLITCH atual, nos oráculos de Ansible, Chef e Puppet.

Versão do artigo: CSVs fornecidos no pacote de replicação, GLITCH-<tech>-oracle.csv (config improved.ini, já
passados pelo fix_glitch_dataset.py, que só renomeia o smell e tira LINE (Ansible) ou CODE (Chef/Puppet); uma
linha por detecção). Lidos do container glitch-replication-package (/RESULTS/<tech>/oracle-dataset-analysis/).
Conferência: a mesma contagem a partir da saída bruta do E1 (results/e1/glitch-improved-<tech>-raw.csv), que
deve bater.
Versão atual: results/raw/e2-glitch/<tech>.csv (scripts/e2-rodar-glitch.sh; commit 21db8c4, config padrão).
Sem precisão e recall: só contagens.

Saídas: results/e2/contagens.csv (tech, smell, nome no CSV do artigo, n_artigo, n_atual, diferença)
        results/e2/contagens.md
Uso: python3 scripts/e2-contagens.py   (da raiz do projeto; container glitch-replication-package rodando)
"""
import csv
import io
import re
import subprocess
from collections import Counter

TECHS = ['ansible', 'chef', 'puppet']
# nomes usados pelo fix_glitch_dataset.py (versão do artigo) -> código do GLITCH
FIX = {
    'hardcoded-secret': 'sec_hard_secr', 'empty-password': 'sec_empty_pass', 'use of http': 'sec_https',
    'improper ip address binding': 'sec_invalid_bind', 'no-integrity-check': 'sec_no_int_check',
    'suspicious comment': 'sec_susp_comm', 'hardcoded-username': 'sec_hard_user',
    'hardcoded-password': 'sec_hard_pass', 'admin-by-default': 'sec_def_admin',
    'missing default case statement': 'sec_no_default_switch', 'weak cryptography algorithms': 'sec_weak_crypt',
}
NOME_FIX = {v: k for k, v in FIX.items()}
# nomes da Tabela 1/seção 2 do artigo (arXiv 2205.14371)
NOME_ARTIGO = {
    'sec_def_admin': 'Admin by default', 'sec_empty_pass': 'Empty password',
    'sec_hard_secr': 'Hard-coded secret', 'sec_hard_pass': 'Hard-coded secret (password)',
    'sec_hard_user': 'Hard-coded secret (user)', 'sec_invalid_bind': 'Unrestricted IP Address',
    'sec_susp_comm': 'Suspicious comment', 'sec_https': 'Use of HTTP without SSL/TLS',
    'sec_no_int_check': 'No integrity check', 'sec_weak_crypt': 'Use of weak cryptography algorithms',
    'sec_no_default_switch': 'Missing Default in Case Statement',
}
SEC = re.compile(r',\d+,(sec_[a-z_]+),')


def artigo(tech):
    txt = subprocess.run(['docker', 'exec', 'glitch-replication-package', 'cat',
                          f'/RESULTS/{tech}/oracle-dataset-analysis/GLITCH-{tech}-oracle.csv'],
                         capture_output=True, text=True, check=True).stdout
    c = Counter()
    for row in csv.reader(io.StringIO(txt)):
        if not row or row[0] == 'PATH':
            continue
        err = row[1] if tech == 'ansible' else row[2]   # Ansible: PATH,ERROR,CODE; Chef/Puppet: PATH,LINE,ERROR
        c[FIX[err]] += 1
    return c


def bruto(path):
    c = Counter()
    for line in open(path, encoding='utf-8', errors='replace'):
        if line.startswith('+') or line.startswith('|'):
            break   # tabela de estatísticas no fim
        m = SEC.search(line)
        if m:
            c[m.group(1)] += 1
    return c


def main():
    rows = []
    for tech in TECHS:
        a = artigo(tech)
        conf = bruto(f'results/e1/glitch-improved-{tech}-raw.csv')
        assert conf == a, f'{tech}: CSV fornecido ≠ saída bruta do E1: {a} × {conf}'
        n = bruto(f'results/raw/e2-glitch/{tech}.csv')
        for s in sorted(set(a) | set(n) | {k for k in NOME_FIX if k in NOME_ARTIGO}):
            if tech == 'ansible' and s in ('sec_no_default_switch',) and not a[s] and not n[s]:
                continue   # sem case statement em Ansible
            rows.append({'tech': tech, 'smell': s, 'nome_artigo': NOME_ARTIGO.get(s, '(não existe no artigo)'),
                         'nome_csv_artigo': NOME_FIX.get(s, ''), 'n_artigo': a[s], 'n_atual': n[s],
                         'diferenca': n[s] - a[s]})
        rows.append({'tech': tech, 'smell': 'TOTAL', 'nome_artigo': '', 'nome_csv_artigo': '',
                     'n_artigo': sum(a.values()), 'n_atual': sum(n.values()),
                     'diferenca': sum(n.values()) - sum(a.values())})

    campos = list(rows[0].keys())
    with open('results/e2/contagens.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(rows)

    md = ['# E2 — detecções por smell: GLITCH do artigo × GLITCH atual', '',
          'Artigo: GLITCH-<tech>-oracle.csv do pacote de replicação (config improved.ini). '
          'Atual: commit 21db8c4 (v2.0.0), config padrão (configs/default.ini), `--smell-types security`, '
          '`--folder-strategy include-all`. Só contagens de detecções (sem precisão e recall).', '']
    for tech in TECHS:
        md += [f'## {tech.capitalize()}', '', '| Smell (código) | Nome no artigo | Artigo | Atual | Diferença |',
               '|---|---|---|---|---|']
        for r in rows:
            if r['tech'] != tech:
                continue
            s = '**TOTAL**' if r['smell'] == 'TOTAL' else f"`{r['smell']}`"
            md.append(f"| {s} | {r['nome_artigo']} | {r['n_artigo']} | {r['n_atual']} | {r['diferenca']:+d} |")
        md.append('')
    md += ['## Observações (detalhes no NOTES.md, seção E2)', '',
           '- `sec_hard_secr`: a versão do artigo emitia hard_secr também em cada local com hard_pass/hard_user '
           '(Ansible 16 de 19, Chef 40 de 46, Puppet 51 de 66); a atual não duplica. É a maior parte da queda do total.',
           '- Valores vazios (`password: \'\'`) e expressões/booleanos (`\'True\'`, `pick(...)`) não viram mais '
           'hard_pass/hard_user na versão atual (a config padrão tem `null_values = ["nil", ""]`).',
           '- Algumas detecções mudaram de linha (ex.: invalid_bind no Puppet, 81 → 84); a contagem por smell não depende disso.',
           '- Arquivos não analisados pela versão atual: Ansible 1 (vars só com expressão Jinja); Puppet 2 (arquivos '
           'C# e Haskell com extensão .pp no oráculo); Chef 0.', '']
    open('results/e2/contagens.md', 'w', encoding='utf-8').write('\n'.join(md))
    for r in rows:
        print(f"{r['tech']:8} {r['smell']:32} {r['n_artigo']:4} {r['n_atual']:4} {r['diferenca']:+4d}")


if __name__ == '__main__':
    main()
