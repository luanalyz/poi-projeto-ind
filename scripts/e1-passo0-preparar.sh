#!/usr/bin/env bash
# E1 passo 0: prepara o pacote de replicação do GLITCH (figshare 10.6084/m9.figshare.19726603.v2).
# 1) confere o SHA1 de glitch-latest.tar e carrega a imagem glitch:latest (se ainda não existir);
# 2) cria o container glitch-replication-package (se ainda não existir) e o inicia;
# 3) backup de /RESULTS/<tech>/oracle-dataset-analysis em /root/e1/original/<tech> dentro do container,
#    antes de qualquer execução (o oracle_results.sh do Puppet sobrescreve new/). Não refaz se já existir.
# Idempotente. Uso: scripts/e1-passo0-preparar.sh   (da raiz do projeto, com glitch-latest.tar nela)
set -euo pipefail
SHA1=3d97ad9c3e39feb42a0ba065049aba907002b185
C=glitch-replication-package

if ! docker image inspect glitch:latest >/dev/null 2>&1; then
  echo "$SHA1  glitch-latest.tar" | sha1sum -c -
  docker load -i glitch-latest.tar
fi
if ! docker container inspect "$C" >/dev/null 2>&1; then
  docker run -dit --name "$C" glitch:latest /bin/bash >/dev/null
fi
docker start "$C" >/dev/null
for tech in ansible chef puppet; do
  docker exec "$C" bash -lc "
    if [ -d /root/e1/original/$tech ]; then echo 'backup $tech já existe'; else
      mkdir -p /root/e1/original && cp -a /RESULTS/$tech/oracle-dataset-analysis /root/e1/original/$tech && echo 'backup $tech ok'; fi"
done
