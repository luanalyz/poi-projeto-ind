#!/usr/bin/env bash
# E2: roda o GLITCH atual (imagem e3-glitch, commit 21db8c4) nos três oráculos do E1.
# 1) copia /RESULTS/<tech>/oracle-dataset do container glitch-replication-package para data/e2/<tech>/
#    (só leitura no container; não toca nos arquivos do pacote);
# 2) roda `glitch lint --tech <tech> --smell-types security --csv --folder-strategy include-all`
#    com a config padrão da versão atual (configs/default.ini; sem --config), rede desligada, pasta montada
#    só leitura. include-all = cada arquivo analisado individualmente (a unidade do oráculo é o arquivo).
# Saídas: results/raw/e2-glitch/<tech>.csv (stdout em CSV), <tech>.stderr, tempos em results/raw/e2-tempos.csv
# Uso: scripts/e2-rodar-glitch.sh   (da raiz do projeto)
set -euo pipefail
IMG=e3-glitch
RAW=results/raw/e2-glitch
mkdir -p data/e2 "$RAW"
docker start glitch-replication-package >/dev/null

echo "tech,n_arquivos,segundos,exit" > results/raw/e2-tempos.csv
for tech in ansible chef puppet; do
  if [ ! -d "data/e2/$tech/oracle-dataset" ]; then
    mkdir -p "data/e2/$tech"
    docker cp "glitch-replication-package:/RESULTS/$tech/oracle-dataset" "data/e2/$tech/"
  fi
  n=$(find "data/e2/$tech/oracle-dataset" -type f | wc -l)
  ini=$(date +%s)
  set +e
  docker run --rm --network none -v "$PWD/data/e2/$tech/oracle-dataset:/oracle:ro" -w / --entrypoint glitch "$IMG" \
    lint --tech "$tech" --smell-types security --csv --folder-strategy include-all /oracle \
    > "$RAW/$tech.csv" 2> "$RAW/$tech.stderr"
  rc=$?
  set -e
  fim=$(date +%s)
  echo "$tech,$n,$((fim-ini)),$rc" >> results/raw/e2-tempos.csv
  echo "$tech: $n arquivos, $((fim-ini)) s, exit $rc, $(grep -c ',sec_' "$RAW/$tech.csv" || true) linhas de alerta"
done
docker image inspect "$IMG" --format 'imagem {{.Id}}' | tee "$RAW/imagem.txt"
(cd data/e2 && find . -type f -print0 | sort -z | xargs -0 sha1sum) > "$RAW/SHA1SUMS-oraculos.txt"
