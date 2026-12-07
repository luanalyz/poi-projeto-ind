# Reprodução do GLITCH + extensão para Terraform

Reprodução experimental do GLITCH, detector poliglota de security smells em IaC ([Saavedra; Ferreira, ASE 2022](https://doi.org/10.1145/3551349.3556945), [arXiv 2205.14371](https://arxiv.org/abs/2205.14371)).
E1 reproduz a precisão e o recall dos oráculos de Ansible, Chef e Puppet com o pacote de replicação; E2 compara as detecções da versão atual ([sr-lab/GLITCH](https://github.com/sr-lab/GLITCH) @ `21db8c4`) com as da versão do artigo; E3 aplica o GLITCH a 30 repositórios Terraform da amostra de Verdet et al. (EMSE 2025), compara com o Checkov e estima a precisão por validação manual.
Decisões, versões, hashes e problemas encontrados estão em [NOTES.md](NOTES.md).

## Requisitos

- Linux amd64 com Docker (testado com 29.4.3, sem sudo).
- Python 3.10+ no host, só biblioteca padrão (testado com 3.14). Git e curl.
- Disco: ~10 GB (glitch-latest.tar 1,7 GB + imagem do pacote 4,2 GB + imagens do E3 ~1,4 GB + clones ~0,8 GB).
- Rede para baixar o pacote, construir as imagens e clonar os repositórios do E3. As análises rodam com `--network none`.

Todos os comandos rodam da raiz do repositório.

## Como rodar (ordem: E1 → E3 → E2)

### E1 — reprodução da acurácia (~11 min no total)

Requer `glitch-latest.tar` na raiz (ver [O que não está no repo](#o-que-não-está-no-repo)).

```bash
scripts/e1-passo0-preparar.sh                       # carrega a imagem, cria o container, faz backup dos CSVs
for t in ansible chef puppet; do
  scripts/e1-passo1-metricas-fornecidas.sh $t       # métricas dos CSVs fornecidos no pacote
  scripts/e1-passo2-oracle-results.sh $t            # reexecuta SLAC/SLIC + GLITCH (Ansible <1 min, Chef ~9 min, Puppet ~40 s)
  scripts/e1-passo3-diff.sh $t                      # fornecidos × regerados
  scripts/e1-passo4-glitch-stderr.sh $t             # GLITCH com stderr capturado (erros de parse)
  scripts/e1-passo5-copiar.sh $t                    # copia do container para results/e1/
  python3 scripts/e1-compara-metricas.py $t
done
python3 scripts/e1-resumo.py
```

### E3 — Terraform (~30 min + tempo de clone)

```bash
scripts/e3-baixar-verdet.sh                  # arquivos do pacote de Verdet et al. (commit fixado) → data/verdet/
python3 scripts/e3-sorteio.py                # sorteio dos 30 repos (seed 2308) → results/e3/amostra.csv
python3 scripts/e3-metadados-repos.py        # metadados (usa o cache em results/raw/e3-github-api/)
python3 scripts/e3-clonar.py                 # clones e checkout dos snapshots (~820 MB) → data/repos/
scripts/e3-build-ferramentas.sh              # imagens e3-glitch (GLITCH 21db8c4 + lib Rego) e e3-checkov (3.4.14)
scripts/e3-rodar-ferramentas.sh              # GLITCH ~8 min, Checkov ~6 min
python3 scripts/e3-normalizar.py             # → results/e3/alertas.csv, falhas-parse.csv
python3 scripts/e3-mapeamento.py             # mapeamento Checkov → GLITCH e sobreposição
python3 scripts/e3-mascarar.py               # mascara credenciais nos arquivos versionados
python3 scripts/e3-precisao.py               # precisão a partir da validação revisada
```

A validação manual já está em `results/e3/validacao-glitch.csv`, com os rótulos revisados (`revisado=sim`). **Não rode `e3-amostra-validacao.py` para só reproduzir os números:** ele regera a amostra com os rótulos em branco. Ele, `e3-propor-rotulos.py` (proposta de rótulos) e `e3-teste-python-falhas.sh` (teste Python 3.14 × 3.11) documentam como a validação e o diagnóstico foram feitos.

### E2 — versão atual nos oráculos (~6 min)

Usa a imagem `e3-glitch` do E3 e o container do E1.

```bash
scripts/e2-rodar-glitch.sh                   # copia os oráculos para data/e2/ e roda o GLITCH atual
scripts/e2-diagnostico-ansible.sh            # identifica os arquivos Ansible com erro
python3 scripts/e2-contagens.py              # → results/e2/contagens.{csv,md}
```

## Resultados principais

| Experimento | Arquivo | Conteúdo |
|---|---|---|
| E1 | [results/e1/resumo.md](results/e1/resumo.md) | Precisão e recall por smell × Tabelas 8–10 do artigo |
| E2 | [results/e2/contagens.md](results/e2/contagens.md) | Detecções por smell, versão do artigo × atual |
| E3 | [results/e3/precisao.md](results/e3/precisao.md) | Precisão do GLITCH (IC 95% de Wilson) por smell e por tipo de repo |
| E3 | [results/e3/sobreposicao.md](results/e3/sobreposicao.md) | Sobreposição de alertas GLITCH × Checkov |

Saídas brutas das ferramentas ficam em `results/raw/`; tempos em `results/raw/*tempos.csv`.

## O que não está no repo

| Item | Como recriar |
|---|---|
| `glitch-latest.tar` | Pacote de replicação do GLITCH: <https://doi.org/10.6084/m9.figshare.19726603.v2>. SHA1 `3d97ad9c3e39feb42a0ba065049aba907002b185` (conferido pelo `e1-passo0-preparar.sh`). |
| `data/repos/` | Clones dos 30 repos do E3 nos snapshots: `e3-clonar.py`. Commits em `results/e3/snapshots.csv`. |
| `data/verdet/` | `e3-baixar-verdet.sh` (SHA1SUMS dentro da pasta). |
| `data/e2/` | Oráculos copiados do container: `e2-rodar-glitch.sh` (SHA1 em `results/raw/e2-glitch/SHA1SUMS-oraculos.txt`). |
| `data/readmes/` | `e3-metadados-repos.py`. |
| `data/sem-mascara/` | Originais antes do mascaramento; recriados pelo `e3-mascarar.py` ao mascarar uma execução nova. |
| `refs/` | PDFs dos artigos (GLITCH arXiv 2205.14371; Verdet et al. arXiv 2308.03952). |

Repositórios do E3 podem ter sido apagados ou reescritos desde os snapshots; nesse caso o `e3-clonar.py` falha ou substitui o repo pelo próximo reserva, e a troca fica registrada em `snapshots.csv`.

## Credenciais

Alguns repositórios analisados têm credenciais hard-coded, e algumas parecem reais. Nos arquivos versionados do E3 (`alertas.csv`, validação, saídas brutas do GLITCH e do Checkov), os valores dos alertas de segredo e senha foram mascarados: ficam os 2 primeiros caracteres e o tamanho, por exemplo `"6G…(20)"` (`scripts/e3-mascarar.py`). As saídas do E1 e do E2 reproduzem trechos dos oráculos públicos do pacote de replicação e não foram mascaradas.
