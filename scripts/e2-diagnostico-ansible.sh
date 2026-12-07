#!/usr/bin/env bash
# E2: o stderr do GLITCH atual no Ansible tem tracebacks sem nome de arquivo. Este script roda o GLITCH
# arquivo por arquivo (mesmas flags de e2-rodar-glitch.sh) e registra quais arquivos geram traceback.
# Saída: results/raw/e2-glitch/ansible-por-arquivo.csv (arquivo,n_tracebacks,erro,n_alertas)
# Uso: scripts/e2-diagnostico-ansible.sh   (da raiz do projeto; depois de e2-rodar-glitch.sh)
set -euo pipefail
docker run --rm --network none -v "$PWD/data/e2/ansible/oracle-dataset:/oracle:ro" -w / --entrypoint bash e3-glitch -c '
  echo "arquivo,n_tracebacks,erro,n_alertas"
  for f in /oracle/*; do
    glitch lint --tech ansible --smell-types security --csv "$f" > /tmp/out.csv 2> /tmp/err.txt || true
    tb=$(grep -c "Traceback ====" /tmp/err.txt || true)
    erro=$(grep -E "^[A-Za-z_.]+(Error|Exception): |^NoneType: None" /tmp/err.txt | sort -u | tr "\n," "; " | cut -c1-150)
    al=$(grep -c ",sec_" /tmp/out.csv || true)
    echo "$(basename "$f"),$tb,$erro,$al"
  done' > results/raw/e2-glitch/ansible-por-arquivo.csv
awk -F, 'NR>1 && $2>0' results/raw/e2-glitch/ansible-por-arquivo.csv
