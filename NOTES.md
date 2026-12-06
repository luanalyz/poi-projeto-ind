# NOTES — reprodução GLITCH

## Ambiente / versões
- Imagem `glitch:latest`: sha256:b4debf2e867b90d960a0443fd2b3389293aee1cdea5faf22ecd866a160558f64, amd64, criada 2022-08-29.
- /GLITCH (versão do artigo): commit 91831ed97abc1379d8c3db9dacb86b40d09508f9 (2022-08-06), pacote `glitch` 0.1.0, Python 3.9.12.
- Configs: improved.ini sha1 e80e2af6ce25ca0355df4580cd29de25208a273b; SLAC_ansible.ini sha1 b4583187dae8c5f691e106de23a0f76b55d9a925.
- Artigo de referência: refs/glitch-arxiv-2205.14371.pdf (sha1 e1705b03131f86850e960e1bb450d9e957a324d8). Texto extraído com `pdftotext -layout`.

## E1 — Ansible
- Passo 2 (`oracle_results.sh`) rodado pelo bash do container (está no .bash_history). Tempo total não registrado: o `time` escreve no stderr do shell, fora do `tee`. Os três estágios levam ~1–2 s cada segundo as barras de progresso.
- Passo 1: métricas dos CSVs fornecidos == métricas da reexecução (results/e1/metricas-fornecidas-ansible.txt vs execucao-ansible.log).
- Passo 3: GLITCH-SLAC e GLITCH idênticos byte a byte; SLAC tem md5 diferente mas é idêntico ordenado (só a ordem das linhas muda). results/e1/diff-ansible.txt.
- Passo 4: stderr do GLITCH (improved) = 4 linhas "Ansible - Cannot detect file type" para 4 arquivos do oráculo, todos rotulados `none` e só com comentários/`---`. Sem efeito nas métricas (contam como none sem detecção). Explica "Total IaC files 77" e LOC 4173 vs 81 arquivos e 4185 LOC da Tabela 6 do artigo.
- Passo 6: results/e1/tabela-ansible.md — todos os valores e médias batem com a Tabela 8.

## Correções ao planejamento inicial
- Numeração das tabelas no arXiv: 7 = concordância entre raters; Ansible = 8, Chef = 9, Puppet = 10.
- `puppet/oracle-dataset-analysis/new/` NÃO vem vazio: tem 3 CSVs de 2022-08-29 do próprio pacote (copiados no backup). Rodar o oracle_results.sh do Puppet vai sobrescrevê-los (o backup cobre).
- Casamento com o oráculo: a coluna LINE do GLITCH é descartada, mas o calculate-metrics.py lê a linha indicada pelo oráculo no arquivo-fonte e exige que chave e valor detectados apareçam nela (comentário suspeito: texto igual). Não é só arquivo+smell.
- Médias do artigo = média simples das linhas numéricas (exclui N/I, N/D, N/A), incluindo "No smell".

## E1 — Chef
- oracle_results.sh: 8m59s (SLAC via foodcritic, 1 processo Ruby por arquivo: 7,7 min). O "exit 1" do comando foi de um diff de conferência meu, não do pacote.
- Chef/Puppet: GLITCH roda sem `--dataset` (oráculo do Chef fica em `oracle-dataset/recipes/`) e o calculate-metrics.py casa por arquivo + smell + **LINE** (diferente do Ansible).
- `chef/oracle-dataset-analysis/calculate-metrics.py.orig` difere do .py só em imprimir "N/A" em vez de "N/D".
- Passo 3: 3 CSVs idênticos (ordenados). Passo 4: 2 "Could not parse file" (roles cassandra_client e statsd_server), ambos `none` no oráculo.
- Métricas: idênticas aos fornecidos e à Tabela 9 (todas as células e médias).

## E1 — Puppet
- oracle_results.sh: 40 s. Regerou `new/` (sobrescreveu os CSVs de 2022, que estão no backup e são idênticos aos regerados, ordenados).
- Passo 3: idênticos aos fornecidos. Passo 4: stderr vazio.
- Métricas: idênticas à Tabela 10 em todas as células. Média de precisão do GLITCH: 0.69 vs 0.68 no artigo. O artigo faz a média dos valores arredondados (0.684); com valores exatos dá 0.686.

## E1 — conclusão
- QP1: reproduzido. 0 células divergentes nas Tabelas 8–10; 1 média difere por arredondamento. Resumo: results/e1/resumo.md (gerado por scripts/e1-resumo.py).

## E3 — Terraform: fonte da amostra
- Artigo-base: Verdet, Hamdaqa, Da Silva, Khomh. Publicado na Empirical Software Engineering (2025) 30:74 com o título "Assessing the adoption of security policies by developers in Terraform across different cloud providers" (DOI 10.1007/s10664-024-10610-0). O preprint arXiv 2308.03952 v1 (2023-08-07) tem outro título: "Exploring Security Practices in Infrastructure as Code: An Empirical Study". Volume/número conferido no PDF da versão publicada em publications.polymtl.ca/63257; a página da Springer pede login e não foi lida. O texto usado aqui é o do preprint (refs/, fora do git).
- Data Availability do preprint: aponta para o pacote github.com/averdet/master-terraform-sec-adoption. Público, sem licença. Fixado no commit 4fd6c747c7fb9d8d4fb2734f4e4da423e128f17d (2024-11-12).
- Listas: aws/csv/dataset.csv (401 linhas, 394 únicos; artigo: 401), azure/csv/azure_dataset_filtered.csv (136; artigo: 137), google/csv/google_dataset_filtered.csv (274; artigo: 274). Sem hash de commit.
- Armadilhas: azure/csv/dataset.csv e google/csv/dataset.csv são cópias da lista AWS; o README da Azure é cópia do da AWS (datas erradas). 16 repos aparecem em mais de um provedor.
- Resultados Checkov do Verdet com data por repo: AWS 369 repos (2022-10-13), Azure 102 (2023-02-20), GCP 213 (2023-04-26). README: análise no commit mais recente disponível na data.
- Checkov do Verdet: versão 2.1.137 (aws/requirements.txt), rodado com lista fixa de checks por provedor (`--check`, ver checkov_looper.py de cada provedor). Resultado por repo × ID de check (passou/falhou com contagem), sem arquivo/linha. Comparação planejada no mesmo nível: mesma versão, mesma lista, mesmo snapshot.
- Arquivos usados baixados por scripts/e3-baixar-verdet.sh no commit fixado, para data/verdet/ (fora do git; SHA1SUMS lá dentro).

## E3 — amostra
- Aprovado: 30 repos, 10 por provedor (AWS, Azure, GCP). Sorteio em scripts/e3-sorteio.py, seed 2308.
- Pool = lista filtrada ∩ repos com resultado Checkov do Verdet, sem duplicados e sem os que aparecem em mais de um provedor: AWS 359, Azure 99, GCP 203.
- Tercis por total de checks do Checkov do Verdet: 3 pequeno, 4 médio e 3 grande por provedor. Faixas: AWS 3–33 / 33–103 / 107–2997; Azure 1–11 / 11–43 / 44–390; GCP 0–12 / 12–38 / 38–2639.
- Disponibilidade via `git ls-remote` (sem clonar): 30/30 acessíveis. Na 1ª rodada um timeout de rede foi contado como indisponível; o script passou a tentar de novo em timeout (3x) e a abortar se persistir. A amostra final é a da 2ª rodada.
- Snapshot a usar: último commit do branch padrão antes da data do Checkov do Verdet (AWS 2022-10-13, Azure 2023-02-20, GCP 2023-04-26). Se não houver, substitui pelo próximo do mesmo tercil em results/e3/sorteio-ordem.csv.
- Situação atual: 7 arquivados; 3 renomeados (primait/nuvola → notdodo/nuvola; tetrateio/tetrate-service-bridge-sandbox → tetratelabs/...; Sumit016/Cloud_Tasks → Azure-Learnings/Cloud_Tasks).
- Decisão: manter a amostra mesmo com repos que parecem violar o critério "Content" do Verdet (cursos, demos, CTF). Cada repo recebe um rótulo de tipo e os resultados são reportados também por tipo.

## E3 — critério de tipo (escrito antes da rotulagem; rotulagem manual pela autora)
- `producao`: usado de verdade por uma organização ou projeto.
- `exemplo-tutorial`: curso, demo, playground ou exemplo de uso.
- `ctf-inseguro`: inseguro de propósito (desafios de segurança ou exemplos de scanner).
- O tipo vale para a data do snapshot: repos arquivados depois, mas em uso na época, contam como `producao`.
- Rótulos propostos pelo Claude (tipo + justificativa de 1 linha em `observacao`), revisados pela autora (`revisado=sim`). Regras de desempate definidas na revisão:
  1. Repo de CTF = `ctf-inseguro` (shellphish/ictf-framework, DragonSecSI/DCTF-2022).
  2. Projeto pessoal sem evidência de uso real = `exemplo-tutorial` (jeremyhahn/hashkube, kvietmeier/Terraform). Homelab em uso = `producao` (jonpulsifer/infra).
  3. Feito para certificação, curso ou formação = `exemplo-tutorial` (diavbolo/realtime-costs: certificação AWS Black Belt). ita-social-projects/OoS-Backend: não deu para confirmar que esteve no ar (nem o README do backend nem o do frontend indicam URL de produção; o projeto é da SoftServe IT Academy) → `exemplo-tutorial`.
  4. snyk/policy-engine e primait/nuvola: pendentes até o clone. Se os .tf forem fixtures de teste, o rótulo passa a ser por arquivo.
- Resultado (28 revisados + 2 pendentes): AWS 2 produção, 4 exemplo, 2 CTF, 2 pendentes; Azure 2 produção, 8 exemplo; GCP 6 produção, 3 exemplo, 1 CTF.
- Insumo: results/e3/repos-tipo.md (descrição, tópicos e primeiras linhas do README, **atuais**, não do snapshot; gerado por scripts/e3-metadados-repos.py). Rótulos em results/e3/rotulos-tipo.csv. READMEs completos em data/readmes/ (fora do git). terrascan-example e tf-playground não têm README hoje.

## Ameaças à validade (E3)
- Tipo de repo confundido com provedor: na amostra, GCP concentra `producao` (6/10) e Azure concentra `exemplo-tutorial` (8/10). Diferenças entre provedores (prevalência de smells, concordância com o Checkov) podem refletir o tipo de repo e não o provedor. Mitigação: reportar os resultados também por tipo e, onde o n permitir, por provedor × tipo.
- Rotulagem de tipo feita com metadados e README atuais (não do snapshot) e por uma só pessoa (proposta pelo Claude, revisada pela autora).

## E3 — clone e snapshots
- Script: scripts/e3-clonar.py. Clone parcial (`--filter=blob:none`) em data/repos/, checkout destacado, sem submódulos. Resultado: results/e3/snapshots.csv (repo, branch padrão, commit, data do commit, nº de .tf); log em results/raw/e3-clonar.log.
- Snapshot = último commit da linha principal do branch padrão (`git rev-list --first-parent`) com data de committer anterior a 00:00 UTC da data do Checkov do Verdet: AWS 2022-10-13, Azure 2023-02-20, GCP 2023-04-26. `--first-parent` evita pegar commit de outra branch que só entrou no branch padrão depois da data.
- `commits_no_dia_limite`: commits da linha principal feitos no próprio dia do Checkov, que o Verdet pode ter analisado e nós não. 4 repos têm commits assim: CDCgov/trusted-intermediary (1), googlecloudrobotics/core (1), GoogleCloudPlatform/cloud-sql-proxy-operator (2), ita-social-projects/OoS-Backend (1). Os outros 26 têm 0.
- Snapshots antigos (último commit bem antes do limite): Artemmkin/terraform-statelock 2018-02-27, jeremyhahn/hashkube 2018-04-23, cloud-security-musings/terrascan-example 2020-01-13, nickjacques/example-gcp-iap… 2021-08-18.
- Substituição: jonpulsifer/infra (GCP, grande) → PaloAltoNetworks/terraform-google-vmseries-modules (próximo reserva do tercil; snapshot 9ce939c4e7, 2023-04-20). Motivo: o `main` atual junta 12 históricos (12 commits raiz, de 2018 a 2025) e a linha principal começa em 2025-03-21. Sem `--first-parent` existe um commit de 2023-04-25 alcançável, mas não dá para saber qual dos 12 históricos era o repo analisado pelo Verdet; qualquer escolha seria palpite.
- Tamanho total dos clones: ~800 MB.

## E3 — .tf dos 2 repos pendentes (no snapshot)
- snyk/policy-engine (56c6d2d254, 172 .tf): 149 em pkg/internal/terraform/configs/**/testdata (fixtures de teste do pacote `configs` do próprio Terraform, copiado para dentro do repo; incluem arquivos inválidos de propósito: invalid-files, error-files…), 22 em pkg/input/golden_test/tf (golden tests do parser da Snyk), 1 em examples/. Nenhum .tf é infraestrutura em uso.
- primait/nuvola (4770156606, 25 .tf): todos em assets/demos/{demo1,demo2}. O README do demo1 diz que o Terraform "will create and setup a vulnerable environment" para demonstrar escalada de privilégio. Inseguro de propósito.
