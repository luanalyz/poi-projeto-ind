#!/usr/bin/env bash
# E1 passo 1: calcula métricas dos CSVs fornecidos no pacote (somente leitura).
# Uso: ./e1-passo1-metricas-fornecidas.sh <ansible|chef|puppet>
set -euo pipefail
tech="$1"
docker exec glitch-replication-package bash -lc "
  cd /RESULTS/$tech/oracle-dataset-analysis
  out=/root/e1/metricas-fornecidas-$tech.txt
  : > \$out
  for f in \$(ls *.csv | grep -v -E '^oracle[_-]dataset.csv\$'); do
    echo \"######## \$f ########\" >> \$out
    python3 calculate-metrics.py \$f >> \$out 2>&1
    echo >> \$out
  done
  cat \$out
"
