#!/usr/bin/env python3
"""Gera results/e1/resumo.md comparando as Tabelas 8 (Ansible), 9 (Chef) e 10 (Puppet) do artigo
(arXiv 2205.14371, transcritas de refs/glitch-arxiv-2205.14371.txt) com a reexecução
(results/e1/metricas-reexec-<tech>.json, gerado por e1-compara-metricas.py).

Média da reexecução: média simples só das células em que o artigo tem número
(o artigo exclui N/I, N/D, N/A; onde ele põe N/I o script imprime 0.0 ou N/D).
Uso: python3 scripts/e1-resumo.py   (da raiz do projeto)
"""
import json

# smell do artigo -> chave impressa pelo calculate-metrics.py
KEYS = [
    ('Admin by default', 'admin-by-default'),
    ('Empty password', 'empty-password'),
    ('Hard-coded secret', 'hardcoded-secret'),
    ('Invalid IP address binding', 'improper ip address binding'),
    ('Suspicious comment', 'suspicious comment'),
    ('Use of HTTP without TLS', 'use of http'),
    ('No integrity check', 'no-integrity-check'),
    ('Use of weak crypto alg.', 'weak cryptography algorithms'),
    ('Missing default case statement', 'missing default case statement'),
    ('No smell', 'none'),
]

# (occ, base P, base R, glitch-base P, glitch-base R, glitch P, glitch R, ) ; média na última linha
PAPER = {
    'ansible': ('Tabela 8', 'SLAC', [
        (7, 'N/I', 'N/I', 'N/I', 'N/I', '1.00', '1.00'),
        (1, '1.00', '1.00', '1.00', '1.00', '1.00', '1.00'),
        (8, '0.32', '1.00', '0.32', '1.00', '0.42', '1.00'),
        (1, '1.00', '1.00', '1.00', '1.00', '1.00', '1.00'),
        (6, '0.67', '0.67', '0.67', '0.67', '0.75', '1.00'),
        (20, '0.71', '1.00', '0.71', '1.00', '0.95', '1.00'),
        (1, '0.00', '0.00', '0.00', '0.00', '0.00', '0.00'),
        (0, 'N/I', 'N/I', 'N/I', 'N/I', 'N/D', 'N/D'),
        (0, 'N/A', 'N/A', 'N/A', 'N/A', 'N/A', 'N/A'),
        (69, '0.98', '0.87', '0.98', '0.88', '1.00', '0.94'),
    ], ('0.67', '0.79', '0.67', '0.79', '0.77', '0.87')),
    'chef': ('Tabela 9', 'SLAC', [
        (37, '0.00', '0.00', 'N/D', '0.00', '0.94', '0.41'),
        (4, '0.00', '0.00', '1.00', '0.75', '1.00', '0.75'),
        (13, '0.13', '0.54', '0.20', '0.69', '0.20', '0.69'),
        (7, '1.00', '1.00', '1.00', '1.00', '1.00', '1.00'),
        (4, '0.80', '1.00', '0.80', '1.00', '0.40', '1.00'),
        (13, '0.71', '0.92', '0.71', '0.92', '0.71', '0.92'),
        (6, '0.20', '0.33', '1.00', '0.33', '1.00', '1.00'),
        (1, '0.25', '1.00', '0.25', '1.00', '0.50', '1.00'),
        (20, '1.00', '0.45', '1.00', '0.95', '1.00', '0.95'),
        (43, '0.85', '0.79', '0.95', '0.93', '0.95', '0.88'),
    ], ('0.49', '0.60', '0.77', '0.76', '0.77', '0.86')),
    'puppet': ('Tabela 10', 'SLIC', [
        (14, 'N/D', '0.00', 'N/D', '0.00', '0.81', '0.93'),
        (5, '0.60', '0.60', '1.00', '1.00', '1.00', '1.00'),
        (11, '0.10', '0.73', '0.14', '0.82', '0.14', '0.82'),
        (6, '1.00', '1.00', '1.00', '1.00', '1.00', '1.00'),
        (9, '0.75', '1.00', '0.60', '1.00', '0.39', '1.00'),
        (5, '0.38', '1.00', '0.42', '1.00', '0.45', '1.00'),
        (1, 'N/I', 'N/I', 'N/I', 'N/I', 'N/D', '0.00'),
        (4, '0.43', '0.75', '0.50', '0.75', '0.57', '1.00'),
        (10, 'N/I', 'N/I', '0.83', '1.00', '0.83', '1.00'),
        (52, '0.95', '0.71', '0.98', '0.77', '0.97', '0.71'),
    ], ('0.60', '0.72', '0.68', '0.82', '0.68', '0.85')),
}


def isnum(s):
    try:
        float(s); return True
    except (TypeError, ValueError):
        return False


def cell(paper, new):
    """Formata 'artigo / reexec' com marca de igualdade."""
    if new is None:
        return f'{paper} (não calc.)'
    if isnum(new):
        r = f'{float(new):.2f}'
        if isnum(paper):
            return f'{r} =' if r == paper else f'**{paper} / {r} ≠**'
        return f'{paper} / {r}*'
    if new == paper:
        return f'{new} ='
    return f'{paper} / {new}*'


def avg_cell(paper_avg, vals):
    if not vals:
        return paper_avg
    r = f'{sum(vals) / len(vals):.2f}'
    return f'{r} =' if r == paper_avg else f'**{paper_avg} / {r} ≠**'


out = ['# E1 — resumo: artigo (arXiv 2205.14371) vs reexecução do pacote de replicação', '',
       'Formato: valor reexecutado arredondado a 2 casas; "=" quando igual ao artigo; '
       '"art / novo" quando a notação difere; **negrito ≠** quando o número difere.',
       'Média da reexecução: média simples das células em que o artigo tem número (exclui N/I, N/D, N/A).', '']
total_diff = 0
for tech, (tab, base, rows, avgs) in PAPER.items():
    data = json.load(open(f'results/e1/metricas-reexec-{tech}.json'))
    tools = [base, f'GLITCH-{base}', 'GLITCH']
    out += [f'## {tech.capitalize()} ({tab})', '',
            f'| Smell | Occ. | {base} P | {base} R | GLITCH({base}) P | GLITCH({base}) R | GLITCH P | GLITCH R |',
            '|---|---|---|---|---|---|---|---|']
    sums = [[] for _ in range(6)]
    for (name, key), (occ, *pvals) in zip(KEYS, rows):
        cells = []
        for i, pv in enumerate(pvals):
            tool, s = tools[i // 2], 'PR'[i % 2]
            nv = data.get(tool, {}).get(s, {}).get(key)
            c = cell(pv, nv)
            total_diff += '≠' in c
            cells.append(c)
            if isnum(pv) and isnum(nv):
                sums[i].append(float(nv))
        out.append(f'| {name} | {occ} | ' + ' | '.join(cells) + ' |')
    avg_cells = [avg_cell(a, v) for a, v in zip(avgs, sums)]
    total_diff += sum('≠' in c for c in avg_cells)
    out += ['| **Média** | | ' + ' | '.join(avg_cells) + ' |', '']

out += ['\\* Diferença só de notação: o script imprime N/D ou 0.0 onde o artigo usa N/I (smell não implementado na ferramenta) '
        'ou N/D. "(não calc.)": o calculate-metrics.py daquela tech não tem a categoria.', '',
        f'**Células numéricas divergentes: {total_diff}.**', '',
        'Única divergência (Puppet, média de precisão do GLITCH, 0.68 vs 0.69) é de arredondamento: '
        'o artigo faz a média dos valores já arredondados a 2 casas (6.16/9 = 0.684 → 0.68); '
        'com os valores exatos dá 0.686 → 0.69. Todas as células individuais batem.', '',
        '## Execução', '',
        '- CSVs regerados idênticos aos fornecidos nas 3 techs (ordenados; no SLAC/Ansible só a ordem muda). '
        'No Puppet também idênticos aos CSVs de 2022 que já vinham em `new/`.',
        '- Métricas dos CSVs fornecidos == métricas da reexecução (scripts/e1-compara-metricas.py).',
        '- Tempo do oracle_results.sh: Ansible não medido (~5 s pelas barras de progresso); Chef 8m59s '
        '(SLAC/foodcritic ~7,7 min); Puppet 40 s.',
        '- stderr do GLITCH (improved): Ansible 4 arquivos "Cannot detect file type"; Chef 2 "Could not parse file"; '
        'Puppet nenhum. Todos os 6 arquivos são `none` no oráculo, então as métricas não mudam.', '']
open('results/e1/resumo.md', 'w').write('\n'.join(out))
print('\n'.join(out))
