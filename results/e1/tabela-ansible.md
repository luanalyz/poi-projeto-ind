# E1 — Ansible: artigo (arXiv 2205.14371, Tabela 8) vs reexecução

Valores reexecutados arredondados a 2 casas. "=" indica igual ao artigo após arredondamento.
Média: calculada sobre as linhas numéricas (exclui N/I, N/D, N/A), mesmo critério que reproduz as médias do artigo.

| Smell | Occ. | SLAC P art/novo | SLAC R art/novo | GLITCH(SLAC) P | GLITCH(SLAC) R | GLITCH P | GLITCH R |
|---|---|---|---|---|---|---|---|
| Admin by default | 7 | N/I / N/D* | N/I / 0.00* | N/I / N/D* | N/I / 0.00* | 1.00 = | 1.00 = |
| Empty password | 1 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Hard-coded secret | 8 | 0.32 = | 1.00 = | 0.32 = | 1.00 = | 0.42 = | 1.00 = |
| Invalid IP address binding | 1 | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = | 1.00 = |
| Suspicious comment | 6 | 0.67 = | 0.67 = | 0.67 = | 0.67 = | 0.75 = | 1.00 = |
| Use of HTTP without TLS | 20 | 0.71 = | 1.00 = | 0.71 = | 1.00 = | 0.95 = | 1.00 = |
| No integrity check | 1 | 0.00 = | 0.00 = | 0.00 = | 0.00 = | 0.00 = | 0.00 = |
| Use of weak crypto alg. | 0 | N/I (não calc.) | N/I | N/I | N/I | N/D (não calc.) | N/D |
| Missing default case | 0 | N/A (não calc.) | N/A | N/A | N/A | N/A | N/A |
| No smell | 69 | 0.98 = (0.9836) | 0.87 = (0.8696) | 0.98 = (0.9839) | 0.88 = (0.8841) | 1.00 = | 0.94 = (0.9420) |
| **Média** | | 0.67 = | 0.79 = | 0.67 = | 0.79 = | 0.77 = | 0.87 = |

\* Notação: o script imprime N/D / 0.0 onde o artigo põe N/I (smell não implementado no SLAC). Não é divergência.
Weak crypto e Missing default case não estão no dicionário do calculate-metrics.py de Ansible; os valores do artigo para eles não saem do script.

**Resultado: 100% reproduzido.** Os CSVs fornecidos e os regerados dão métricas idênticas, e os CSVs são idênticos linha a linha (SLAC só muda a ordem).
