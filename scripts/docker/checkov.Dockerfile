# Checkov (versão atual na data da execução) para o E3.
ARG CHECKOV_VERSION=3.4.14
FROM python:3.12-slim-bookworm
ARG CHECKOV_VERSION
RUN python -m pip install --no-cache-dir "checkov==${CHECKOV_VERSION}"
WORKDIR /work
ENTRYPOINT ["checkov"]
