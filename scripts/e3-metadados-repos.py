#!/usr/bin/env python3
"""E3: coleta metadados dos 30 repos da amostra para a rotulagem manual de tipo (feita pela autora, não por script).

Para cada repo de results/e3/amostra.csv:
  - metadados da API do GitHub (descrição, tópicos, arquivado, nome atual, branch padrão), com cache em
    results/raw/e3-github-api/<owner>_<repo>.json (só chama a API se não houver cache; a API sem token
    permite 60 chamadas/h). Redirecionamento de repo renomeado é seguido.
  - README atual do branch padrão via raw.githubusercontent.com (fora do limite da API), salvo completo em
    data/readmes/ (fora do git: conteúdo de terceiros); só as primeiras linhas entram na tabela.
Obs.: descrição, tópicos e README são os ATUAIS, não os do snapshot analisado.

Saídas: results/e3/repos-tipo.md (tabela para leitura) e results/e3/rotulos-tipo.csv (coluna `tipo` vazia).
Uso: python3 scripts/e3-metadados-repos.py   (da raiz do projeto)
"""
import csv
import json
import os
import re
import urllib.error
import urllib.request

UA = {'User-Agent': 'repro-client'}
API_CACHE = 'results/raw/e3-github-api'
READMES = 'data/readmes'
README_NAMES = ['README.md', 'readme.md', 'Readme.md', 'README.MD', 'README.rst', 'README', 'README.txt', 'README.adoc']
N_LINES = 5
MAX_CHARS = 300


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def repo_meta(repo):
    path = os.path.join(API_CACHE, repo.replace('/', '_') + '.json')
    if not os.path.exists(path):
        data = json.loads(get(f'https://api.github.com/repos/{repo}'))  # urllib segue o 301
        json.dump(data, open(path, 'w'), indent=1)
    return json.load(open(path))


def readme(full_name, branch):
    for name in README_NAMES:
        try:
            text = get(f'https://raw.githubusercontent.com/{full_name}/{branch}/{name}').decode('utf-8', 'replace')
            return name, text
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
    return None, ''


SKIP = re.compile(r'^\s*(\[?!\[|<img|<p\b|</p>|<a\b|</a>|<div|</div>|<br|<!--|-->|\.\. image::|:[a-z]+:|---+$|===+$)', re.I)


def first_lines(text):
    out = []
    for line in text.splitlines():
        s = line.strip()
        if not s or SKIP.match(s):
            continue
        s = re.sub(r'<[^>]+>', '', s).strip()  # tags HTML soltas (ex.: <h1 align=center>)
        if s:
            out.append(s)
        if len(out) == N_LINES:
            break
    joined = ' / '.join(out)
    return joined[:MAX_CHARS] + ('…' if len(joined) > MAX_CHARS else '')


def md(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')


def main():
    os.makedirs(API_CACHE, exist_ok=True)
    os.makedirs(READMES, exist_ok=True)
    rows = list(csv.DictReader(open('results/e3/amostra.csv')))
    out = []
    for r in rows:
        m = repo_meta(r['repo'])
        name, text = readme(m['full_name'], m['default_branch'])
        if name:
            open(os.path.join(READMES, r['repo'].replace('/', '_') + '__' + name), 'w').write(text)
        out.append({
            'provedor': r['provedor'], 'tercil': r['tercil'], 'repo': r['repo'],
            'nome_atual': m['full_name'] if m['full_name'] != r['repo'] else '',
            'arquivado': 'sim' if m.get('archived') else '',
            'descricao': m.get('description') or '',
            'topicos': ', '.join(m.get('topics') or []),
            'readme': f'[{name}] ' + first_lines(text) if name else '(sem README)',
        })

    rotulos = 'results/e3/rotulos-tipo.csv'
    if os.path.exists(rotulos):  # nunca sobrescrever rótulos já preenchidos
        print(f'{rotulos} já existe: mantido sem alteração.')
    else:
        with open(rotulos, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['provedor', 'tercil', 'repo', 'nome_atual', 'arquivado',
                                              'tipo', 'observacao', 'revisado'])
            w.writeheader()
            for o in out:
                w.writerow({k: o.get(k, '') for k in w.fieldnames})

    lines = ['# E3 — repos da amostra para rotulagem de tipo', '',
             'Metadados e README **atuais** (não do snapshot). Rotular em `rotulos-tipo.csv`, coluna `tipo`:',
             '`producao` | `exemplo-tutorial` | `ctf-inseguro` (critério em NOTES.md).', '',
             '| # | Provedor | Tercil | Repo | Descrição | Tópicos | README (primeiras linhas) |',
             '|---|---|---|---|---|---|---|']
    for i, o in enumerate(out, 1):
        nome = o['repo'] + (f' → {o["nome_atual"]}' if o['nome_atual'] else '') + (' (arquivado)' if o['arquivado'] else '')
        lines.append(f'| {i} | {o["provedor"]} | {o["tercil"]} | {md(nome)} | {md(o["descricao"])} | '
                     f'{md(o["topicos"])} | {md(o["readme"])} |')
    open('results/e3/repos-tipo.md', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
