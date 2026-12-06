# GLITCH atual (sr-lab/GLITCH) para o E3, com a biblioteca Rego compilada do mesmo commit.
# O Dockerfile oficial do GLITCH não inclui a lib Rego (checagens em Rego ficariam de fora).
ARG GLITCH_COMMIT=21db8c43a57b9606b12c980f3895c1210bd3af10
# Base Python (pyproject do GLITCH declara python = "^3.10"; o Dockerfile oficial usa 3.14-slim-trixie)
ARG PY_IMAGE=python:3.14-slim-trixie

FROM golang:1.24-bookworm AS rego
ARG GLITCH_COMMIT
RUN git clone https://github.com/sr-lab/GLITCH.git /src && git -C /src checkout --quiet ${GLITCH_COMMIT}
WORKDIR /src/glitch/rego/rego_python/src/rego_python/go
RUN GOOS=linux GOARCH=amd64 go build -o /out/librego-linux-amd64.so -buildmode=c-shared regolib.go

FROM ${PY_IMAGE}
ARG GLITCH_COMMIT
RUN apt-get update && apt-get install -y --no-install-recommends git ruby \
    && apt-get clean && rm -rf /var/lib/apt/lists/*
RUN git clone https://github.com/sr-lab/GLITCH.git /usr/src/glitch \
    && git -C /usr/src/glitch checkout --quiet ${GLITCH_COMMIT}
COPY --from=rego /out/librego-linux-amd64.so /usr/src/glitch/glitch/rego/rego_python/src/rego_python/bin/
WORKDIR /usr/src/glitch
# Dependências git do pyproject apontam para branches; as pontas atuais conferem com o poetry.lock
# (python-hcl2 986d879aa…) — registrado no NOTES. pip freeze salvo pelo script de build.
RUN python -m pip install --no-cache-dir -e .
RUN python -c "from glitch.rego.rego_python.src.rego_python import run_rego; print('Rego OK')"
WORKDIR /work
ENTRYPOINT ["glitch"]
