#!/usr/bin/env bash
# E1 passo 3: compara CSVs fornecidos (backup em /root/e1/original) com os gerados em new/.
# Uso: ./e1-passo3-diff.sh <ansible|chef|puppet>
set -uo pipefail
tech="$1"
docker exec glitch-replication-package bash -lc "
  orig=/root/e1/original/$tech
  cd /RESULTS/$tech/oracle-dataset-analysis
  out=/root/e1/diff-$tech.txt
  : > \$out
  for f in new/*.csv; do
    b=\$(basename \$f)
    echo \"######## \$b (< original, > new) ########\" >> \$out
    echo \"linhas: original=\$(wc -l < \$orig/\$b) new=\$(wc -l < \$f)\" >> \$out
    diff <(sort \$orig/\$b) <(sort \$f) >> \$out && echo 'IDENTICOS (ordenados)' >> \$out
    echo >> \$out
  done
  cat \$out
"
