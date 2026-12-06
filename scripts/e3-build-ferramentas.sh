#!/usr/bin/env bash
# E3: constrói as imagens do GLITCH (atual) e do Checkov e registra versões/digests em results/raw/e3-ferramentas/.
# Uso: scripts/e3-build-ferramentas.sh   (da raiz do projeto)
set -euo pipefail
out=results/raw/e3-ferramentas; mkdir -p "$out"
docker build -q -t e3-glitch -f scripts/docker/glitch.Dockerfile scripts/docker > /dev/null
docker build -q -t e3-checkov -f scripts/docker/checkov.Dockerfile scripts/docker > /dev/null
{
  echo "e3-glitch  $(docker image inspect e3-glitch --format '{{.Id}}')"
  echo "e3-checkov $(docker image inspect e3-checkov --format '{{.Id}}')"
  echo "glitch commit: $(docker run --rm --entrypoint git e3-glitch -C /usr/src/glitch rev-parse HEAD)"
  echo "checkov: $(docker run --rm e3-checkov --version)"
  echo "python glitch: $(docker run --rm --entrypoint python e3-glitch --version)"
  echo "python checkov: $(docker run --rm --entrypoint python e3-checkov --version)"
  echo "librego sha1: $(docker run --rm --entrypoint sha1sum e3-glitch /usr/src/glitch/glitch/rego/rego_python/src/rego_python/bin/librego-linux-amd64.so | cut -d' ' -f1)"
} | tee "$out/versoes.txt"
docker run --rm --entrypoint pip e3-glitch freeze > "$out/pip-freeze-glitch.txt"
docker run --rm --entrypoint pip e3-checkov freeze > "$out/pip-freeze-checkov.txt"
grep -i -E "hcl2|jinja" "$out/pip-freeze-glitch.txt"
