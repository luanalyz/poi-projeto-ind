#!/usr/bin/env python3
"""E3: clona os repos da amostra em data/repos/ e faz checkout do snapshot.

Snapshot = último commit da linha principal do branch padrão (git rev-list --first-parent) com data de
committer anterior a 00:00 UTC da data do Checkov do Verdet para o provedor:
  AWS 2022-10-13, Azure 2023-02-20, GCP 2023-04-26.
`commits_no_dia_limite` conta os commits da linha principal feitos no próprio dia do Checkov
(o Verdet pode ter analisado algum deles; serve para avaliar sensibilidade).

Substituição: se o repo não puder ser clonado ou não tiver commit antes do limite, entra o próximo
reserva do mesmo provedor e tercil (ordem de results/e3/sorteio-ordem.csv). A troca fica registrada.

Clone parcial (--filter=blob:none) e checkout destacado; submódulos não são inicializados.
Saída: results/e3/snapshots.csv.  Log: results/raw/e3-clonar.log.
Uso: python3 scripts/e3-clonar.py   (da raiz do projeto; idempotente: reaproveita clones existentes)
"""
import csv
import os
import subprocess
import sys

LIMITE = {'aws': '2022-10-13', 'azure': '2023-02-20', 'gcp': '2023-04-26'}

# Exclusões decididas após inspeção do snapshot (regra registrada no NOTES.md):
# "repo sem IaC real (só fixtures de teste) → substitui pelo próximo reserva do mesmo tercil".
EXCLUIR = {
    'snyk/policy-engine': 'repo sem IaC real (só fixtures de teste)',
    'iriusrisk/startleft': 'repo sem IaC real (só fixtures de teste)',  # 1º substituto do snyk: 17 .tf em tests/resources, 2 em examples/
}
DEST = 'data/repos'
ENV = dict(os.environ, GIT_TERMINAL_PROMPT='0', GIT_LFS_SKIP_SMUDGE='1')
LOG = open('results/raw/e3-clonar.log', 'a')


def log(msg):
    print(msg, flush=True)
    LOG.write(msg + '\n')
    LOG.flush()


def git(*args, cwd=None, check=True):
    p = subprocess.run(['git', '-c', 'credential.helper=', *args], cwd=cwd, env=ENV,
                       capture_output=True, text=True, timeout=1800)
    if check and p.returncode != 0:
        raise RuntimeError(p.stderr.strip().splitlines()[-1] if p.stderr.strip() else f'exit {p.returncode}')
    return p.stdout.strip()


def snapshot(prov, repo):
    """Retorna dict com o snapshot ou levanta RuntimeError com o motivo."""
    if repo in EXCLUIR:
        raise RuntimeError(EXCLUIR[repo])
    d = os.path.join(DEST, repo.replace('/', '__'))
    if not os.path.isdir(os.path.join(d, '.git')):
        git('clone', '--quiet', '--filter=blob:none', '--no-checkout', f'https://github.com/{repo}.git', d)
    branch = git('symbolic-ref', '--short', 'refs/remotes/origin/HEAD', cwd=d).removeprefix('origin/')
    lim = LIMITE[prov]
    sha = git('rev-list', '-1', '--first-parent', f'--before={lim}T00:00:00Z', f'origin/{branch}', cwd=d)
    if not sha:
        raise RuntimeError(f'sem commit antes de {lim}')
    no_dia = git('rev-list', '--count', '--first-parent', f'--after={lim}T00:00:00Z',
                 f'--before={lim}T23:59:59Z', f'origin/{branch}', cwd=d)
    git('checkout', '--quiet', '--detach', sha, cwd=d)
    data = git('show', '-s', '--format=%cI', sha, cwd=d)
    tf = [f for f in git('ls-tree', '-r', '--name-only', sha, cwd=d).splitlines() if f.endswith('.tf')]
    return {'dir': d, 'branch_padrao': branch, 'commit': sha, 'data_commit': data, 'data_limite': lim,
            'commits_no_dia_limite': no_dia, 'n_tf': len(tf)}


def main():
    os.makedirs(DEST, exist_ok=True)
    amostra = list(csv.DictReader(open('results/e3/amostra.csv')))
    ordem = list(csv.DictReader(open('results/e3/sorteio-ordem.csv')))
    reservas = {}
    for o in sorted(ordem, key=lambda o: int(o['ordem'])):
        if o['status'] == 'reserva':
            reservas.setdefault((o['provedor'], o['tercil']), []).append(o['repo'])

    out = []
    for a in amostra:
        prov, terc, repo, substitui = a['provedor'], a['tercil'], a['repo'], ''
        while True:
            try:
                s = snapshot(prov, repo)
                log(f'ok   {prov:5} {terc:7} {repo} {s["commit"][:10]} {s["data_commit"]} tf={s["n_tf"]} no_dia={s["commits_no_dia_limite"]}')
                out.append({'provedor': prov, 'tercil': terc, 'repo': repo, 'status': 'usado',
                            'substitui': substitui, 'motivo': '',
                            **{k: v for k, v in s.items() if k != 'dir'}})
                break
            except (RuntimeError, subprocess.TimeoutExpired) as e:
                log(f'FALHA {prov:5} {terc:7} {repo}: {e}')
                out.append({'provedor': prov, 'tercil': terc, 'repo': repo, 'status': 'substituido',
                            'substitui': substitui, 'motivo': str(e)})
                fila = reservas.get((prov, terc), [])
                if not fila:
                    sys.exit(f'ERRO: sem reservas em {prov}/{terc}')
                substitui, repo = repo, fila.pop(0)
                log(f'     substituto: {repo}')

    campos = ['provedor', 'tercil', 'repo', 'status', 'substitui', 'motivo', 'branch_padrao', 'commit',
              'data_commit', 'data_limite', 'commits_no_dia_limite', 'n_tf']
    with open('results/e3/snapshots.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for o in out:
            w.writerow({k: o.get(k, '') for k in campos})
    log(f'usados={sum(o["status"] == "usado" for o in out)} substituidos={sum(o["status"] == "substituido" for o in out)}')


if __name__ == '__main__':
    main()
