#!/usr/bin/env python3
"""Compara métricas dos CSVs fornecidos (metricas-fornecidas-<tech>.txt) com a reexecução (execucao-<tech>.log).
Uso: python3 scripts/e1-compara-metricas.py <tech>   (lê de results/e1/)"""
import re, sys, json

def parse_blocks(text, headers):
    """headers: lista de (regex_do_cabecalho, nome). Retorna {nome: {'P':{}, 'R':{}}}"""
    out, cur, sec = {}, None, None
    for line in text.splitlines():
        for rx, name in headers:
            if re.search(rx, line):
                cur, sec = name, None
                out[cur] = {'P': {}, 'R': {}}
        if line.strip() == 'PRECISION': sec = 'P'; continue
        if line.strip() == 'RECALL': sec = 'R'; continue
        m = re.match(r'^([a-z][a-z /-]+?) (\S+)$', line.strip())
        if cur and sec and m:
            out[cur][sec][m.group(1)] = m.group(2)
    return out

tech = sys.argv[1]
base = 'SLIC' if tech == 'puppet' else 'SLAC'
forn = open(f'results/e1/metricas-fornecidas-{tech}.txt').read()
exe = open(f'results/e1/execucao-{tech}.log').read()
A = parse_blocks(forn, [(rf'#+ {base}-{tech}', base), (rf'#+ GLITCH-{base}-{tech}', f'GLITCH-{base}'), (rf'#+ GLITCH-{tech}-oracle', 'GLITCH')])
B = parse_blocks(exe, [(rf'^=+ {base} RESULTS', base), (rf'GLITCH \({base}\) RESULTS', f'GLITCH-{base}'), (r'GLITCH improved RESULTS', 'GLITCH')])
ok = True
for tool in A:
    for s in 'PR':
        for k, v in A[tool][s].items():
            w = B.get(tool, {}).get(s, {}).get(k)
            if w != v:
                ok = False; print(f'DIFERENTE {tool} {s} {k}: fornecido={v} reexec={w}')
print('métricas idênticas' if ok else 'há diferenças')
json.dump(B, open(f'results/e1/metricas-reexec-{tech}.json', 'w'), indent=1)
