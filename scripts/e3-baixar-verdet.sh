#!/usr/bin/env bash
# E3: baixa do pacote de replicação do Verdet et al. (commit fixado) só os arquivos usados no E3.
# O pacote não tem licença: os arquivos ficam em data/verdet/ (fora do git).
# Uso: scripts/e3-baixar-verdet.sh   (da raiz do projeto)
set -euo pipefail
COMMIT=4fd6c747c7fb9d8d4fb2734f4e4da423e128f17d
BASE="https://raw.githubusercontent.com/averdet/master-terraform-sec-adoption/$COMMIT"
OUT=data/verdet
FILES=(
  README.md
  # listas de repos
  aws/csv/dataset.csv
  azure/csv/azure_dataset_filtered.csv
  google/csv/google_dataset_filtered.csv
  # resultados Checkov por repo (com data da análise)
  aws/csv/results.csv
  azure/csv/azure_results.csv
  google/csv/google_results.csv
  # políticas selecionadas e scripts/versões do Checkov (para a comparação)
  aws/csv/policies-aws-final.csv
  azure/csv/policies-azure-final.csv
  google/csv/policies-gcp-final.csv
  aws/checkov_looper.py
  azure/checkov_looper.py
  google/checkov_looper.py
  aws/requirements.txt
  aws/README.md
)
for f in "${FILES[@]}"; do
  [[ "$f" == \#* ]] && continue
  mkdir -p "$OUT/$(dirname "$f")"
  curl -fsS -A repro-client "$BASE/$f" -o "$OUT/$f"
done
echo "$COMMIT" > "$OUT/COMMIT"
(cd "$OUT" && find . -type f ! -name SHA1SUMS | sort | xargs sha1sum > SHA1SUMS)
cat "$OUT/SHA1SUMS"
