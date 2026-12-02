# NOTES — reprodução GLITCH

## Ambiente / versões
- Imagem `glitch:latest`: sha256:b4debf2e867b90d960a0443fd2b3389293aee1cdea5faf22ecd866a160558f64, amd64, criada 2022-08-29.
- /GLITCH (versão do artigo): commit 91831ed97abc1379d8c3db9dacb86b40d09508f9 (2022-08-06), pacote `glitch` 0.1.0, Python 3.9.12.
- Configs: improved.ini sha1 e80e2af6ce25ca0355df4580cd29de25208a273b; SLAC_ansible.ini sha1 b4583187dae8c5f691e106de23a0f76b55d9a925.
- Artigo de referência: refs/glitch-arxiv-2205.14371.pdf (sha1 e1705b03131f86850e960e1bb450d9e957a324d8, baixado 2026-12-02). Texto extraído com `pdftotext -layout`.

## E1 — Ansible (2026-12-02)
- Passo 2 (`oracle_results.sh`) rodado às 18:46 UTC pelo bash do container (está no .bash_history). Tempo total não registrado: o `time` escreve no stderr do shell, fora do `tee`. Os três estágios levam ~1–2 s cada segundo as barras de progresso.
- Passo 1: métricas dos CSVs fornecidos == métricas da reexecução (results/e1/metricas-fornecidas-ansible.txt vs execucao-ansible.log).
- Passo 3: GLITCH-SLAC e GLITCH idênticos byte a byte; SLAC tem md5 diferente mas é idêntico ordenado (só a ordem das linhas muda). results/e1/diff-ansible.txt.
- Passo 4: stderr do GLITCH (improved) = 4 linhas "Ansible - Cannot detect file type" para 4 arquivos do oráculo, todos rotulados `none` e só com comentários/`---`. Sem efeito nas métricas (contam como none sem detecção). Explica "Total IaC files 77" e LOC 4173 vs 81 arquivos e 4185 LOC da Tabela 6 do artigo.
- Passo 6: results/e1/tabela-ansible.md — todos os valores e médias batem com a Tabela 8.

## Correções ao planejamento inicial
- Numeração das tabelas no arXiv: 7 = concordância entre raters; Ansible = 8, Chef = 9, Puppet = 10.
- `puppet/oracle-dataset-analysis/new/` NÃO vem vazio: tem 3 CSVs de 2022-08-29 do próprio pacote (copiados no backup). Rodar o oracle_results.sh do Puppet vai sobrescrevê-los (o backup cobre).
- Casamento com o oráculo: a coluna LINE do GLITCH é descartada, mas o calculate-metrics.py lê a linha indicada pelo oráculo no arquivo-fonte e exige que chave e valor detectados apareçam nela (comentário suspeito: texto igual). Não é só arquivo+smell.
- Médias do artigo = média simples das linhas numéricas (exclui N/I, N/D, N/A), incluindo "No smell".

## E1 — Chef (2026-12-02)
- oracle_results.sh: 8m59s (SLAC via foodcritic, 1 processo Ruby por arquivo: 7,7 min). O "exit 1" do comando foi de um diff de conferência meu, não do pacote.
- Chef/Puppet: GLITCH roda sem `--dataset` (oráculo do Chef fica em `oracle-dataset/recipes/`) e o calculate-metrics.py casa por arquivo + smell + **LINE** (diferente do Ansible).
- `chef/oracle-dataset-analysis/calculate-metrics.py.orig` difere do .py só em imprimir "N/A" em vez de "N/D".
- Passo 3: 3 CSVs idênticos (ordenados). Passo 4: 2 "Could not parse file" (roles cassandra_client e statsd_server), ambos `none` no oráculo.
- Métricas: idênticas aos fornecidos e à Tabela 9 (todas as células e médias).

## E1 — Puppet (2026-12-02)
- oracle_results.sh: 40 s. Regerou `new/` (sobrescreveu os CSVs de 2022, que estão no backup e são idênticos aos regerados, ordenados).
- Passo 3: idênticos aos fornecidos. Passo 4: stderr vazio.
- Métricas: idênticas à Tabela 10 em todas as células. Média de precisão do GLITCH: 0.69 vs 0.68 no artigo. O artigo faz a média dos valores arredondados (0.684); com valores exatos dá 0.686.

## E1 — conclusão
- QP1: reproduzido. 0 células divergentes nas Tabelas 8–10; 1 média difere por arredondamento. Resumo: results/e1/resumo.md (gerado por scripts/e1-resumo.py).
