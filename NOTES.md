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
- Validação manual concentrada em repos de exemplo: dos 66 alertas validados, só 6 são de repos de produção (54 exemplo-tutorial, 6 ctf-inseguro). A precisão estimada reflete sobretudo código de exemplo/tutorial e pode não generalizar para IaC de produção. Reportar a precisão também por tipo de repo, com o n de cada estrato.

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

## E3 — decisões sobre os pendentes e substitutos
- primait/nuvola = `ctf-inseguro` (todos os .tf em assets/demos/, ambiente vulnerável de propósito).
- PaloAltoNetworks/terraform-google-vmseries-modules (substituto de jonpulsifer/infra) = `producao`; 29 de 68 .tf em examples/.
- Regra nova: repo sem IaC real (só fixtures de teste) → substitui pelo próximo reserva do mesmo tercil. Implementada como lista `EXCLUIR` em scripts/e3-clonar.py.
  - snyk/policy-engine → excluído. 1º reserva do tercil grande da AWS: iriusrisk/startleft (snapshot 00976510bc), também sem IaC real (17 .tf em tests/resources, 2 em examples/) → excluído pela mesma regra. 2º reserva: heldersepu/hs-scripts (usado; rótulo proposto `exemplo-tutorial`, a revisar).

## Escopo revisado (E2 e E3)
- E3 sem comparação com o Checkov do Verdet. Checkov na versão atual, rodado por nós. Mapeamento Checkov → GLITCH só nas categorias com correspondência direta. Validação manual de até 10 alertas por smell do GLITCH.
- E2 só com contagens de detecções por smell nos oráculos (sem adaptador para precisão e recall).
- Consequência: `data_limite`/`commits_no_dia_limite` do snapshots.csv continuam documentando a escolha do snapshot (mesma época da amostra do Verdet), mas não são mais usados para comparar com o Checkov dele.

## E3 — ferramentas
- GLITCH atual: sr-lab/GLITCH commit 21db8c43a57b9606b12c980f3895c1210bd3af10 (versão 2.0.0 no pyproject), Python 3.14.10. Imagem `e3-glitch` (scripts/docker/glitch.Dockerfile).
  - Dependências git apontam para branches no pyproject; as pontas usadas conferem com o poetry.lock: python-hcl2 (fork Nfsaavedra, branch feature/hcl2-reverse-transformer) 986d879aa65e800322221d61169d52d5111ce7e6; Jinja2 (fork Nfsaavedra, branch tok_loc) ab3be80906494926ab47da0b103af6fa2c6ca544. pip freeze em results/raw/e3-ferramentas/.
  - Parte das checagens do GLITCH é em Rego e precisa da lib nativa `librego-linux-amd64.so`. O Dockerfile oficial do GLITCH NÃO a inclui (as checagens Rego ficariam de fora). Compilamos a lib do código Go do mesmo commit (go 1.24, OPA v1.12.3 pelo go.mod); sha1 a14bcbef5822a0e888634ff13f57c6dc4b739e05. O build verifica o import do Rego.
- Checkov 3.4.14 (versão atual no PyPI na execução), Python 3.12.16. Imagem `e3-checkov`.
- Digests das imagens, versões e pip freeze: results/raw/e3-ferramentas/ (scripts/e3-build-ferramentas.sh).

## E3 — execução (scripts/e3-rodar-ferramentas.sh)
- Containers com `--network none` e repo montado só leitura; o script confere que cada clone está no commit do snapshot antes de rodar.
- GLITCH: `lint --tech terraform --smell-types security --csv --folder-strategy include-all` (cada .tf analisado isoladamente). Com `project` e `module` o parser quebra (57 e 7 tracebacks do lark no repo QuiNovas/terraform-aws-cloudfront) e não sai nenhum alerta; `include-all` não teve erro nesse repo.
- Checkov: `-d repo --framework terraform -o json --skip-download`. Exit 1 = há checks falhando (normal). JSON completo (~46 MB) guardado em .json.gz (1,3 MB).
- Tempo total: GLITCH 472 s, Checkov 343 s (results/raw/e3-tempos.csv).
- 1109 .tf nos 30 snapshots (8 em pastas de teste, 97 em pastas de exemplo).
- Arquivos que o GLITCH não analisou: 79 de 1109 (7,1%), em 15 repos (27 só no DCTF-2022). 25 erros de parse (`Could not parse file`; causas: AttributeError 'Tree' object has no attribute 'type' ×20, KeyError de token ×5) + 54 exceções durante a análise (`Unknown Error`: AttributeError 'Token' object has no attribute 'as_dict' ×47, 'NoneType' object has no attribute 'strip' ×7). Nos dois casos o arquivo sai sem alertas e o CSV do GLITCH não avisa; só o stderr diz. Lista em results/e3/falhas-parse.csv. Checkov: 0 erros de parse.

## E3 — normalização (scripts/e3-normalizar.py)
- results/e3/alertas.csv: 898 alertas do GLITCH (27 smells) + 2150 do Checkov (328 regras; só failed_checks).
- O CSV do GLITCH não usa aspas e descrição/código podem ter vírgula: o parser separa por posição (caminho, linha, regra) e divide o resto por heurística (sugestão "Suggestion: ….", ou descrição genérica "Nome - texto (CWE-n)"). Funcionou em 898/898. O trecho de código da validação vem do arquivo, não do CSV.
- "Duplicados" por (repo, arquivo, linha, regra): GLITCH 103 alertas extras = atributos diferentes faltando no mesmo bloco (alertas distintos, mantidos); Checkov 221 extras = mesmo código reportado por instância de count/for_each/módulo. Na sobreposição, a unidade é o local distinto (repo, arquivo, linha, regra).
- pasta_exemplo_teste: por nome de diretório no caminho (teste: test/tests/testdata/fixtures/golden_test/e2e/testing/spec; exemplo: example(s)/sample(s)/demo(s)).
- tipo_repo vem de rotulos-tipo.csv (todos revisados; heldersepu/hs-scripts = exemplo-tutorial, revisado pela autora).

## E3 — mapeamento e sobreposição (scripts/e3-mapeamento.py)
- Mapeamento Checkov → GLITCH por palavra-chave no nome do check, em ordem, só com correspondência direta; PROPOSTA a revisar (results/e3/mapeamento-checkov-glitch.csv, coluna `criterio`). 128 de 328 regras mapeadas, cobrindo 840 de 2150 alertas do Checkov.
- Ajustes depois da 1ª revisão do mapeamento: "rotation" sozinho saiu de KMS (pegava rotação de segredos do CSI); TLS/SSL antes de "encrypt" (CKV_AZURE_44); logging antes de HTTPS e HTTPS só com a palavra "https" (CKV_AZURE_63/18/160); "project-wide ssh keys" → sec_key_management porque o GLITCH reporta esse mesmo atributo nesse smell.
- Checks de 0.0.0.0/0 mapeiam para dois smells do GLITCH (sec_network_security_rules e sec_invalid_bind).
- Coincidência: mesmo repo e arquivo, linha do GLITCH dentro do intervalo do recurso do Checkov, regra mapeada para o smell. Escopos: todos e sem pastas de exemplo/teste. results/e3/sobreposicao.{csv,md}.

## E3 — amostra de validação (scripts/e3-amostra-validacao.py)
- Só os smells que existem no artigo original e têm alertas em Terraform: sec_hard_secr, sec_hard_pass, sec_hard_user, sec_susp_comm, sec_https, sec_invalid_bind, sec_weak_crypt, sec_def_admin, sec_empty_pass. Os smells específicos de Terraform (logging, key_management, missing_encryption, access_control, integrity_policy etc.) ficam só na tabela de sobreposição, sem validação manual.
- Até 10 alertas por smell, sorteio simples com seed 2205; smells com ≤ 10 alertas entram inteiros (4 de 9: def_admin 5, empty_pass 1, hard_pass 5, hard_secr 5). Total 66. Ordem embaralhada.
- Versões anteriores, substituídas antes da rotulagem: 27 smells/230 alertas; depois 10 smells/76 alertas (com sec_integrity_policy, retirado porque não é o smell do artigo).
- Trecho = linhas L-3..L+6 do arquivo no snapshot. A coincidência com o Checkov fica de fora de propósito (evitar viés).
- Critério de VP/FP: definições do artigo original (seção 2), no topo de results/e3/validacao-glitch.md. O artigo tem um só smell "Hard-coded secret" (usuários e senhas incluídos); o GLITCH atual o divide em sec_hard_secr, sec_hard_pass e sec_hard_user, e os três usam essa definição.
- Composição: exemplo-tutorial 54, ctf-inseguro 6, producao 6.
- Rótulos VP/FP propostos pelo Claude (scripts/e3-propor-rotulos.py) e revisados pela autora (coluna revisado). Critério: definições do artigo ao pé da letra, mais as regras extras da autora: hard_secr/hard_pass VP se o valor literal é segredo/senha (mesmo de exemplo), FP se variável, string vazia ou nome de recurso; hard_user VP se há nome de usuário literal; susp_comm VP só com indicação de defeito/pendência (TODO, FIXME, HACK, bug), FP se só link ou comentário comum; weak_crypt FP quando MD5/SHA-1 não é usado para segurança (ex.: filemd5 para etag); invalid_bind VP quando 0.0.0.0 é atribuído a serviço ou regra de rede. Dúvida real: justificativa "dúvida: …" e vp_fp vazio.
- Regras decididas na revisão da autora (aplicadas em scripts/e3-propor-rotulos.py):
  - https: recurso web sem https_only = VP ("configuração aceita HTTP sem TLS (https_only ausente)"). São 5 (ids 3, 26, 30, 40, 61), marcados com criterio_https=atributo_ausente; a precisão do https é reportada com e sem eles, porque a definição do artigo fala em "using HTTP" e esses alertas são omissão de atributo, não uso de URL http://.
  - invalid_bind em regra de egress = FP ("regra de saída, não expõe o serviço"): ids 36, 52, 57. Ingress, firewall do GCP e firewall do Azure SQL (0.0.0.0–0.0.0.0) = VP. Rotas 0.0.0.0/0 em route table = FP (não é serviço nem regra de acesso).
  - #63 = FP: a linha apontada é a lista except da network policy do K8s (exceção de bloqueio).
  - def_admin com leitura estrita de "specifying default users": só usuário padrão do sistema é VP (Administrator do Windows); nomes escolhidos pelo autor que contêm "admin" (psqladmin, adminuser, sqladmin) = FP.
  - hard_user com usuário padrão de SO (ubuntu, ec2-user, Administrator) = VP (há nome de usuário literal). São 6 (ids 15, 27, 28, 50, 51, 55), marcados com criterio_user=usuario_padrao, para citar na discussão a precisão do hard_user sem eles (usuário padrão de SO não é segredo no sentido usual).
- Revisão da autora: as 66 linhas com revisado=sim, sem mudança de rótulo em relação à proposta com as regras acima.
- Precisão: scripts/e3-precisao.py → results/e3/precisao.{csv,md}, por smell (mais a linha "Hard-coded secret" do artigo = hard_secr+hard_pass+hard_user), por tipo de repo, https com/sem atributo ausente, hard_user com/sem usuário padrão de SO e geral; IC 95% de Wilson. O script só roda com todas as linhas revisado=sim. A precisão é da amostra (até 10 por smell), sem ponderar pelo total de alertas de cada smell.

## E3 — versão do Python do GLITCH
- pyproject do GLITCH (21db8c4): `python = "^3.10"` (>= 3.10, < 4.0). O Dockerfile oficial usa python:3.14-slim-trixie; usamos o mesmo.
- Teste (scripts/e3-teste-python-falhas.sh): os 79 .tf que falharam rodados de novo em Python 3.14.10 (e3-glitch) e 3.11.18 (e3-glitch-py311, mesma imagem com PY_IMAGE=python:3.11-slim-bookworm). Resultado idêntico: 79 falhas nas duas, mesmas causas (47 'Token'.as_dict, 20 'Tree'.type, 7 'NoneType'.strip, 3 KeyError NAME, 1 QMARK, 1 NL_OR_COMMENT). As falhas são bugs do parser/análise do GLITCH, não da versão do Python. Execução mantida em 3.14. Saídas em results/raw/e3-teste-python/.

## E3 — mascaramento de credenciais (scripts/e3-mascarar.py)
- Alguns repos têm credenciais hard-coded com cara de reais (ex.: client_secret do Azure, token no formato de chave do PagerDuty). São públicas na origem, mas não as redistribuímos.
- Máscara: 2 primeiros caracteres + "…(tamanho)". Valores = literal à direita de = ou : nos alertas de sec_hard_secr, sec_hard_pass e sec_empty_pass. Na linha do próprio alerta mascara qualquer tamanho; no resto dos arquivos versionados (alertas.csv, validacao-glitch.*, CSVs brutos do GLITCH, JSONs do Checkov) só valores com ≥ 8 caracteres que não pareçam identificador snake_case (para não corromper "admin" em outros alertas nem nomes de recurso como aws_efs_file_system, que é um falso positivo do GLITCH).
- Originais sem máscara em data/sem-mascara/ (fora do git). Pipeline: e3-normalizar → e3-amostra-validacao → e3-mascarar (idempotente).
- 1ª versão do script mascarava também chaves (ex.: "client_certificate") e identificadores em todos os arquivos; foi desfeita a partir do backup e corrigida antes de versionar.

## E2 — contagens de detecções, GLITCH do artigo × atual (scripts/e2-*.sh, e2-contagens.py)
- Oráculos copiados do container glitch-replication-package (/RESULTS/<tech>/oracle-dataset) para data/e2/<tech>/ (fora do git; SHA1 em results/raw/e2-glitch/SHA1SUMS-oraculos.txt). Ansible 81 arquivos (.yml/.yaml), Chef 80 (.rb, em recipes/), Puppet 80 (.pp).
- Versão atual: imagem e3-glitch (sha256:ad07a0ba…, commit 21db8c4, v2.0.0, Python 3.14). `glitch lint --tech <tech> --smell-types security --csv --folder-strategy include-all`, sem --config (config padrão configs/default.ini), rede desligada. include-all analisa cada arquivo individualmente, como a unidade do oráculo. Tempos: Ansible 42 s, Chef 278 s, Puppet 36 s.
- Versão do artigo: CSVs GLITCH-<tech>-oracle.csv do pacote (config improved.ini; /GLITCH no container, commit 91831ed97abc1379d8c3db9dacb86b40d09508f9). Contagem conferida contra a saída bruta do E1 (results/e1/glitch-improved-<tech>-raw.csv): bate nos três.
- Diferença de config (confundidor): a comparação mistura mudança de código e de config. improved.ini (artigo) × default.ini (atual), seção security: a atual acrescenta null_values = ["nil", ""], "tgz" em download_extensions, "issues" em suspicious_words e chaves para os smells novos (file_commands, obsolete_commands, shell_resources, ip_binding_commands, profile, secrets_white_list etc.).

### Nomes dos smells entre as versões
- Os códigos dos 11 smells do artigo são os mesmos nas duas versões (sec_def_admin, sec_empty_pass, sec_hard_secr, sec_hard_pass, sec_hard_user, sec_invalid_bind, sec_susp_comm, sec_https, sec_no_int_check, sec_weak_crypt, sec_no_default_switch). As descrições em rules.py também.
- Os CSVs do artigo usam os nomes do fix_glitch_dataset.py: hardcoded-secret, hardcoded-password, hardcoded-username, empty-password, use of http, improper ip address binding, no-integrity-check, suspicious comment, admin-by-default, missing default case statement, weak cryptography algorithms.
- O texto do artigo usa outros nomes: "Unrestricted IP Address" (= sec_invalid_bind, "Invalid IP address binding" no GLITCH), "Use of HTTP without SSL/TLS" (= sec_https), e um só "Hard-coded secret" que o GLITCH divide em hard_secr/hard_pass/hard_user.
- Novos na versão atual para todas as techs: sec_full_permission_filesystem (CWE-732) e sec_obsolete_command (CWE-477); não apareceram nos oráculos. Os demais smells novos são só de Terraform.

### Arquivos que a versão atual não analisou
- Ansible: o stderr tem 5 tracebacks sem nome de arquivo; scripts/e2-diagnostico-ansible.sh roda arquivo por arquivo (results/raw/e2-glitch/ansible-por-arquivo.csv). 4 são YAML vazios (só "---"; "NoneType: None", sem perda de conteúdo): bifrost-…-bifrost-test-dhcp-defaults-main.yml, bifrost-…-bifrost-test-inspection-handlers-main.yml, bifrost-…-bifrost-test-vm-handlers-main.yml, tripleo-quickstart-roles-virtbmc-defaults-main.yml. 1 não analisado de fato: ansible-role-container-registry-vars-main.yml (vars com uma expressão Jinja; "ValueError: No Jinja nodes found"); a versão do artigo também não detectou nada nele, e ele tem 1 linha no oráculo.
- Chef: nenhum. (No E1, a versão do artigo não conseguiu parsear 2: cookbooks_ic-hadoop_cluster-roles-cassandra_client.rb e cookbooks_ic-snappy-roles-statsd_server.rb; a atual parseia.)
- Puppet: 2, ambos não são Puppet: mikeedwards83@Glass.Mapper-…-GlassMapperUmb.cs.pp (C#) e thiagoarrais@gtk2hs-…-PixbufData.hs.pp (Haskell), arquivos com extensão .pp no oráculo. A versão do artigo não registrou erro neles (E1, 0 linhas de erro).
- Os erros só aparecem no stderr; o exit code é 0 nos três.

### Resultado (results/e2/contagens.{csv,md})
- Totais: Ansible 74 → 58, Chef 166 → 122, Puppet 197 → 129.
- Quase toda a queda é sec_hard_secr (Ansible 19 → 3, Chef 46 → 5, Puppet 66 → 14): a versão do artigo emitia hard_secr também em cada local com hard_pass/hard_user (Ansible 16 de 19, Chef 40 de 46, Puppet 51 de 66); a atual não duplica (0 locais com hard_secr junto de pass/user).
- Outras quedas: valores vazios ('') deixaram de ser hard_pass (coerente com null_values); valores booleanos/expressões ('True', pick(...)) deixaram de ser hard_user/def_admin (Puppet hard_user 37 → 29, hard_pass 14 → 8).
- Diferenças pequenas: Chef def_admin 16 → 15, no_default_switch 19 → 20, hard_user com 2 locais novos e 2 a menos; weak_crypt Ansible 0 → 1 (lista images em vars com md5sum de imagem baixada; a versão atual reporta na linha do bloco images, 19), Chef 2 → 2 com locais diferentes (sai um SQL com "md5" na linha 125; entram "md5" na linha 129 e require 'digest/sha1'). Puppet invalid_bind mesmo número, mas linha 81 → 84 no mesmo arquivo (mudança na linha reportada).
- Sem precisão e recall (fora do escopo do E2). A comparação de locais por arquivo+linha foi só diagnóstica, para explicar as diferenças.
## E3 — achado: No integrity check desativado em Terraform
- O smell do artigo "No integrity check" é o sec_no_int_check do GLITCH, e deu 0 alertas nos 30 repos. Não é ausência de ocorrências: o smell é implementado em Rego (rego/queries/security/sec_no_int_check.rego) e usa as listas `download_extensions` e `checksum` da configuração. Em configs/terraform.ini as duas são vazias (`download_extensions = []`, `checksum = []`), enquanto configs/default.ini tem extensões (iso, tar, zip…) e checksums (gpg, checksum). Ou seja, na versão atual (21db8c4) o smell fica desativado para Terraform pela própria configuração.
- Consequência: dos 9 smells de segurança do artigo, a extensão Terraform não cobre No integrity check (e não teve alertas de Missing default case statement). O sec_integrity_policy de Terraform é outro smell (tag de imagem mutável, monitoramento de integridade de VM).
- Observação relacionada: como sec_no_int_check é em Rego, ele também não rodaria com o Dockerfile oficial (sem a lib Rego).

## E3 — revisão do mapeamento Checkov → GLITCH
- Regra da revisão: mantém o mapeamento se a configuração do GLITCH (configs/terraform.ini) verifica o mesmo atributo que o check do Checkov.
  - CKV_AWS_338 (retenção de logs ≥ 1 ano): sec_logging verifica retention_in_days de aws_cloudwatch_log_group → mantido. (A semântica difere: o GLITCH aceita qualquer valor da lista de 1 a 3653 dias; o Checkov exige ≥ 365.)
  - CKV_AWS_163 (ECR scan_on_push): o GLITCH verifica scan_on_push em missing_threats_detection_alerts, não em integrity_policy → retirado de sec_integrity_policy.
- Decisões diretas: CKV_AWS_382 (egress 0.0.0.0/0) só com sec_invalid_bind; CKV_AZURE_206 (replicação do Storage do Azure) sem mapeamento.
- Implementado como exceções por ID (REVISAO em scripts/e3-mapeamento.py); as 20 regras com mais alertas têm revisado=sim no CSV, as demais seguem como proposta.
- Resultado: 125 de 328 regras mapeadas, 781 de 2150 alertas do Checkov. Mudanças na sobreposição (escopo todos): integrity_policy Checkov 39 → 10 locais (coincidem 48,7% → 100%; sobra só o CKV_AWS_51, ECR com tag imutável, o mesmo atributo do GLITCH); network_security_rules Checkov 58 → 38 (10,3% → 15,8%); replication Checkov 46 → 28.
- CKV_K8S_14 (tag de imagem de container K8s fixa, não latest): pela mesma regra, sem correspondência. O sec_integrity_policy do GLITCH só verifica image_tag_mutability (aws_ecr_repository) e enable_integrity_monitoring/enable_vtpm (google_compute_instance) → retirado de sec_integrity_policy.

## E3 — correção no mascaramento
- Ao refazer a amostra, o e3-mascarar.py não encontrou valores porque os buscava no alertas.csv já mascarado, e os trechos novos (lidos dos arquivos do snapshot) saíram com credenciais. Corrigido: os valores agora vêm também do alertas.csv sem máscara em data/sem-mascara/ e das linhas '>>' da validação; o script aborta se sobrar algum valor nos arquivos versionados.
