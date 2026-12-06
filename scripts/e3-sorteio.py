#!/usr/bin/env python3
"""E3: sorteio estratificado da amostra Terraform (10 repos por provedor: AWS, Azure, GCP).

Critério (aprovado em 2026-12-06, ver NOTES.md):
  1. Pool por provedor = lista filtrada do Verdet ∩ repos com resultado Checkov do Verdet,
     sem duplicados e sem repos que aparecem em mais de um provedor.
  2. Tercis por total de checks Checkov do Verdet (passed + failed), por posto (empates por nome).
  3. Sorteio com semente fixa: ordem aleatória dentro de cada tercil; pega 3 (pequeno), 4 (médio), 3 (grande).
  4. Disponibilidade via `git ls-remote` (sem clonar). Repo indisponível -> próximo do mesmo tercil.
     (Commit anterior à data do Verdet é verificado só no clone; se faltar, substituição no mesmo tercil.)

Entrada: data/verdet/ (scripts/e3-baixar-verdet.sh).
Saída: results/e3/sorteio-ordem.csv (ordem completa, inclui reservas) e results/e3/amostra.csv.
Uso: python3 scripts/e3-sorteio.py [--sem-rede]   (da raiz do projeto)
"""
import csv
import os
import random
import subprocess
import sys
from collections import Counter

SEED = 2308  # arXiv 2308.03952
PER_TERCIL = {'pequeno': 3, 'medio': 4, 'grande': 3}
V = 'data/verdet'
PROV = {
    'aws':   ('aws/csv/dataset.csv', False, 'aws/csv/results.csv'),
    'azure': ('azure/csv/azure_dataset_filtered.csv', True, 'azure/csv/azure_results.csv'),
    'gcp':   ('google/csv/google_dataset_filtered.csv', True, 'google/csv/google_results.csv'),
}


def read_list(path, header):
    rows = [l.strip() for l in open(os.path.join(V, path)) if l.strip()]
    return rows[1:] if header else rows


def read_results(path):
    out = {}
    for r in csv.DictReader(open(os.path.join(V, path))):
        out[r['Repository Full Name']] = (
            int(r['Passed Check Count']) + int(r['Failed Check Count']),
            r['Check Date'][:10])
    return out


def available(repo, tentativas=3):
    """Timeout é tratado como falha de rede (nova tentativa), não como repo indisponível."""
    env = dict(os.environ, GIT_TERMINAL_PROMPT='0')
    for _ in range(tentativas):
        try:
            p = subprocess.run(['git', '-c', 'credential.helper=', 'ls-remote',
                                f'https://github.com/{repo}.git', 'HEAD'],
                               capture_output=True, text=True, timeout=60, env=env)
            break
        except subprocess.TimeoutExpired:
            continue
    else:
        sys.exit(f'ERRO: timeout {tentativas}x em {repo}; rede instável, rode de novo.')
    if p.returncode == 0 and p.stdout.strip():
        return True, ''
    return False, (p.stderr.strip().splitlines() or ['sem HEAD'])[-1][:120]


def main():
    check_net = '--sem-rede' not in sys.argv
    lists = {p: read_list(f, h) for p, (f, h, _) in PROV.items()}
    count = Counter(r for p in lists for r in set(lists[p]))
    multi = {r for r, c in count.items() if c > 1}

    rng = random.Random(SEED)
    ordem, amostra = [], []
    for prov, (_, _, res) in PROV.items():
        results = read_results(res)
        pool = sorted(r for r in set(lists[prov]) if r in results and r not in multi)
        pool.sort(key=lambda r: (results[r][0], r))
        n = len(pool)
        terc = {'pequeno': pool[:n // 3], 'medio': pool[n // 3: 2 * n // 3], 'grande': pool[2 * n // 3:]}
        print(f'{prov}: lista={len(set(lists[prov]))} com_checkov={sum(r in results for r in set(lists[prov]))} '
              f'multi_provedor={len(set(lists[prov]) & multi)} pool={n} '
              + ' '.join(f'{t}={len(v)}[{results[v[0]][0]}-{results[v[-1]][0]} checks]' for t, v in terc.items()))
        for t, repos in terc.items():
            shuffled = repos[:]
            rng.shuffle(shuffled)
            chosen = 0
            for i, r in enumerate(shuffled, 1):
                status, motivo = '', ''
                if chosen < PER_TERCIL[t]:
                    ok, motivo = available(r) if check_net else (True, 'nao verificado')
                    status = 'selecionado' if ok else 'indisponivel'
                    if ok:
                        chosen += 1
                        amostra.append({'provedor': prov, 'tercil': t, 'repo': r,
                                        'checks_verdet': results[r][0], 'data_verdet': results[r][1]})
                ordem.append({'provedor': prov, 'tercil': t, 'ordem': i, 'repo': r,
                              'checks_verdet': results[r][0], 'data_verdet': results[r][1],
                              'status': status or 'reserva', 'motivo': motivo})

    os.makedirs('results/e3', exist_ok=True)
    for path, rows in [('results/e3/sorteio-ordem.csv', ordem), ('results/e3/amostra.csv', amostra)]:
        with open(path, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    print(f'\nseed={SEED} amostra={len(amostra)} indisponiveis={sum(o["status"] == "indisponivel" for o in ordem)}')


if __name__ == '__main__':
    main()
