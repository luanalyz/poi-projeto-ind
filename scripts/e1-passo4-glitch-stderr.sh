#!/usr/bin/env bash
# E1 passo 4: roda o GLITCH (improved.ini) no oráculo capturando stderr (o oracle_results.sh joga em /dev/null).
# Mesmas flags do oracle_results.sh de cada tech (Ansible usa --dataset; Chef/Puppet não).
# Saída fora do diretório do pacote para não tocar em nada.
# Uso: ./e1-passo4-glitch-stderr.sh <ansible|chef|puppet>
set -euo pipefail
tech="$1"
flags=""; [ "$tech" = ansible ] && flags="--dataset"
docker exec glitch-replication-package bash -lc "
  cd /RESULTS/$tech/oracle-dataset-analysis
  glitch --tech $tech --smells security --csv $flags --config ../../../GLITCH/configs/improved.ini \
    ../oracle-dataset /root/e1/glitch-improved-$tech-raw.csv \
    > /root/e1/glitch-improved-$tech-stdout.log 2> /root/e1/erros-glitch-$tech.log
  echo \"exit=\$?\"
  echo \"stderr: \$(wc -l < /root/e1/erros-glitch-$tech.log) linhas\"
  head -50 /root/e1/erros-glitch-$tech.log
"
