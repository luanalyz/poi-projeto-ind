#!/usr/bin/env bash
# E3: roda GLITCH (atual, include-all, smells de segurança) e Checkov (framework terraform) nos snapshots.
# Pré: scripts/e3-clonar.py e scripts/e3-build-ferramentas.sh. Containers sem rede, repo montado só leitura.
# Saídas brutas: results/raw/e3-glitch/<owner>__<repo>.{csv,stderr} e results/raw/e3-checkov/<owner>__<repo>.{json.gz,stderr}
# Exit 1 do Checkov = há checks falhando (normal).
# Tempos: results/raw/e3-tempos.csv
# Uso: scripts/e3-rodar-ferramentas.sh   (da raiz do projeto)
set -uo pipefail
mkdir -p results/raw/e3-glitch results/raw/e3-checkov
echo "repo,ferramenta,segundos,exit" > results/raw/e3-tempos.csv
python3 -I -c "
import csv
for r in csv.DictReader(open('results/e3/snapshots.csv')):
    if r['status']=='usado': print(r['repo'], r['commit'])
" | while read -r repo commit; do
  d="data/repos/${repo/\//__}"; n="${repo/\//__}"
  head=$(git -C "$d" rev-parse HEAD)
  if [ "$head" != "$commit" ]; then echo "ERRO: $repo em $head, esperado $commit" >&2; exit 1; fi
  t0=$(date +%s)
  docker run --rm --network none -v "$PWD/$d":/work/repo:ro e3-glitch \
    lint --tech terraform --smell-types security --csv --folder-strategy include-all repo \
    > "results/raw/e3-glitch/$n.csv" 2> "results/raw/e3-glitch/$n.stderr"
  e=$?; echo "$repo,glitch,$(( $(date +%s) - t0 )),$e" >> results/raw/e3-tempos.csv
  t0=$(date +%s)
  docker run --rm --network none -v "$PWD/$d":/work/repo:ro e3-checkov \
    -d repo --framework terraform -o json --skip-download \
    > "results/raw/e3-checkov/$n.json" 2> "results/raw/e3-checkov/$n.stderr"
  e=$?; echo "$repo,checkov,$(( $(date +%s) - t0 )),$e" >> results/raw/e3-tempos.csv
  gzip -9f "results/raw/e3-checkov/$n.json"   # JSON completo tem ~46 MB no total; .gz ~ poucos MB
  echo "$repo ok"
done
