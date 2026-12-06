#!/usr/bin/env bash
# E3: roda o GLITCH só nos arquivos de results/e3/falhas-parse.csv (ferramenta=glitch) em duas imagens
# (Python 3.14 = e3-glitch, Python 3.11 = e3-glitch-py311) e compara quantos ainda falham.
# Cada .tf é analisado isoladamente (include-all), então copiar os arquivos não muda o resultado.
# Saída: results/raw/e3-teste-python/{py314,py311}.{csv,stderr} e resumo no stdout.
set -euo pipefail
# imagem com Python 3.11 (mesmo Dockerfile, só muda a base); a de 3.14 vem de e3-build-ferramentas.sh
docker build -q -t e3-glitch-py311 --build-arg PY_IMAGE=python:3.11-slim-bookworm \
  -f scripts/docker/glitch.Dockerfile scripts/docker > /dev/null
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
python3 -I -c "
import csv
for r in csv.DictReader(open('results/e3/falhas-parse.csv')):
    if r['ferramenta']=='glitch': print(r['repo'].replace('/','__')+'/'+r['arquivo'])
" | while read -r rel; do mkdir -p "$tmp/$(dirname "$rel")"; cp "data/repos/$rel" "$tmp/$rel"; done
echo "arquivos copiados: $(find "$tmp" -name '*.tf' | wc -l)"
out=results/raw/e3-teste-python; mkdir -p "$out"
for img in e3-glitch:py314 e3-glitch-py311:py311; do
  name=${img%%:*}; tag=${img##*:}
  docker run --rm --network none -v "$tmp":/work/repo:ro "$name" \
    lint --tech terraform --smell-types security --csv --folder-strategy include-all repo \
    > "$out/$tag.csv" 2> "$out/$tag.stderr" || true
  n=$(tr '\r' '\n' < "$out/$tag.stderr" | grep -c -E '(Could not parse file|Unknown Error): repo/')
  a=$(grep -c -E '^repo/.*,-?[0-9]+,sec_' "$out/$tag.csv" || true)
  echo "$tag: falhas=$n alertas=$a ($(docker run --rm --entrypoint python $name --version))"
done
