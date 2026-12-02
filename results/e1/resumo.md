# E1 — resumo: artigo (arXiv 2205.14371) vs reexecução do pacote de replicação

Formato: valor reexecutado arredondado a 2 casas; "=" quando igual ao artigo; "art / novo" quando a notação difere; **negrito ≠** quando o número difere.
Média da reexecução: média simples das células em que o artigo tem número (exclui N/I, N/D, N/A).

## Ansible (Tabela 8)

| Smell | Occ. | SLAC P | SLAC R | GLITCH(SLAC) P | GLITCH(SLAC) R | GLITCH P | GLITCH R |
|---|---|---|---|---|---|---|---|
| Admin by default | 7 | N/I / N/D* | N/I / 0.00* | N/I / N/D* | N/I / 0.00* | 1.00 = | 1.00 = |
| Empty password | 1 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Hard-coded secret | 8 | 0.32 = | 1.00 = | 0.32 = | 1.00 = | 0.42 = | 1.00 = |
| Invalid IP address binding | 1 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Suspicious comment | 6 | 0.67 = | 0.67 = | 0.67 = | 0.67 = | 0.75 = | 1.00 = |
| Use of HTTP without TLS | 20 | 0.71 = | 1.00 = | 0.71 = | 1.00 = | 0.95 = | 1.00 = |
| No integrity check | 1 | 0.00 = | 0.00 = | 0.00 = | 0.00 = | 0.00 = | 0.00 = |
| Use of weak crypto alg. | 0 | N/I (não calc.) | N/I (não calc.) | N/I (não calc.) | N/I (não calc.) | N/D (não calc.) | N/D (não calc.) |
| Missing default case statement | 0 | N/A (não calc.) | N/A (não calc.) | N/A (não calc.) | N/A (não calc.) | N/A (não calc.) | N/A (não calc.) |
| No smell | 69 | 0.98 = | 0.87 = | 0.98 = | 0.88 = | 1.00 = | 0.94 = |
| **Média** | | 0.67 = | 0.79 = | 0.67 = | 0.79 = | 0.77 = | 0.87 = |

## Chef (Tabela 9)

| Smell | Occ. | SLAC P | SLAC R | GLITCH(SLAC) P | GLITCH(SLAC) R | GLITCH P | GLITCH R |
|---|---|---|---|---|---|---|---|
| Admin by default | 37 | 0.00 = | 0.00 = | N/D = | 0.00 = | 0.94 = | 0.41 = |
| Empty password | 4 | 0.00 = | 0.00 = | 1.00 = | 0.75 = | 1.00 = | 0.75 = |
| Hard-coded secret | 13 | 0.13 = | 0.54 = | 0.20 = | 0.69 = | 0.20 = | 0.69 = |
| Invalid IP address binding | 7 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Suspicious comment | 4 | 0.80 = | 1.00 = | 0.80 = | 1.00 = | 0.40 = | 1.00 = |
| Use of HTTP without TLS | 13 | 0.71 = | 0.92 = | 0.71 = | 0.92 = | 0.71 = | 0.92 = |
| No integrity check | 6 | 0.20 = | 0.33 = | 1.00 = | 0.33 = | 1.00 = | 1.00 = |
| Use of weak crypto alg. | 1 | 0.25 = | 1.00 = | 0.25 = | 1.00 = | 0.50 = | 1.00 = |
| Missing default case statement | 20 | 1.00 = | 0.45 = | 1.00 = | 0.95 = | 1.00 = | 0.95 = |
| No smell | 43 | 0.85 = | 0.79 = | 0.95 = | 0.93 = | 0.95 = | 0.88 = |
| **Média** | | 0.49 = | 0.60 = | 0.77 = | 0.76 = | 0.77 = | 0.86 = |

## Puppet (Tabela 10)

| Smell | Occ. | SLIC P | SLIC R | GLITCH(SLIC) P | GLITCH(SLIC) R | GLITCH P | GLITCH R |
|---|---|---|---|---|---|---|---|
| Admin by default | 14 | N/D = | 0.00 = | N/D = | 0.00 = | 0.81 = | 0.93 = |
| Empty password | 5 | 0.60 = | 0.60 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Hard-coded secret | 11 | 0.10 = | 0.73 = | 0.14 = | 0.82 = | 0.14 = | 0.82 = |
| Invalid IP address binding | 6 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Suspicious comment | 9 | 0.75 = | 1.00 = | 0.60 = | 1.00 = | 0.39 = | 1.00 = |
| Use of HTTP without TLS | 5 | 0.38 = | 1.00 = | 0.42 = | 1.00 = | 0.45 = | 1.00 = |
| No integrity check | 1 | N/I / N/D* | N/I / 0.00* | N/I / N/D* | N/I / 0.00* | N/D = | 0.00 = |
| Use of weak crypto alg. | 4 | 0.43 = | 0.75 = | 0.50 = | 0.75 = | 0.57 = | 1.00 = |
| Missing default case statement | 10 | N/I / N/D* | N/I / 0.00* | 0.83 = | 1.00 = | 0.83 = | 1.00 = |
| No smell | 52 | 0.95 = | 0.71 = | 0.98 = | 0.77 = | 0.97 = | 0.71 = |
| **Média** | | 0.60 = | 0.72 = | 0.68 = | 0.82 = | **0.68 / 0.69 ≠** | 0.85 = |

\* Diferença só de notação: o script imprime N/D ou 0.0 onde o artigo usa N/I (smell não implementado na ferramenta) ou N/D. "(não calc.)": o calculate-metrics.py daquela tech não tem a categoria.

**Células numéricas divergentes: 1.**

Única divergência (Puppet, média de precisão do GLITCH, 0.68 vs 0.69) é de arredondamento: o artigo faz a média dos valores já arredondados a 2 casas (6.16/9 = 0.684 → 0.68); com os valores exatos dá 0.686 → 0.69. Todas as células individuais batem.

## Execução

- CSVs regerados idênticos aos fornecidos nas 3 techs (ordenados; no SLAC/Ansible só a ordem muda). No Puppet também idênticos aos CSVs de 2022 que já vinham em `new/`.
- Métricas dos CSVs fornecidos == métricas da reexecução (scripts/e1-compara-metricas.py).
- Tempo do oracle_results.sh: Ansible não medido (~5 s pelas barras de progresso); Chef 8m59s (SLAC/foodcritic ~7,7 min); Puppet 40 s.
- stderr do GLITCH (improved): Ansible 4 arquivos "Cannot detect file type"; Chef 2 "Could not parse file"; Puppet nenhum. Todos os 6 arquivos são `none` no oráculo, então as métricas não mudam.
