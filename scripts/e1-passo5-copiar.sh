#!/usr/bin/env bash
# E1 passo 5: copia resultados do container para o host.
# Uso: ./e1-passo5-copiar.sh <ansible|chef|puppet>   (rodar da raiz do projeto)
set -euo pipefail
tech="$1"
mkdir -p results/raw
rm -rf results/e1.tmp && docker cp glitch-replication-package:/root/e1 results/e1.tmp
mkdir -p results/e1 && cp -a results/e1.tmp/. results/e1/ && rm -rf results/e1.tmp
rm -rf "results/raw/e1-$tech-oracle-dataset-analysis"
docker cp "glitch-replication-package:/RESULTS/$tech/oracle-dataset-analysis" "results/raw/e1-$tech-oracle-dataset-analysis"
