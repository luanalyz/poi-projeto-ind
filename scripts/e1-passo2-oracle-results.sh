#!/usr/bin/env bash
# E1 passo 2: roda o oracle_results.sh do pacote, com o tempo dentro do log.
# Uso: ./e1-passo2-oracle-results.sh <ansible|chef|puppet>
set -euo pipefail
tech="$1"
docker exec glitch-replication-package bash -lc "
  cd /RESULTS/$tech/oracle-dataset-analysis
  { time ./oracle_results.sh ; } 2>&1 | tee /root/e1/execucao-$tech.log
"
