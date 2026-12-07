# E3 — precisão estimada do GLITCH (validação manual)

66 alertas validados (até 10 por smell, seed 2205), rótulos revisados pela autora. Precisão = VP/(VP+FP); IC de 95% de Wilson. Amostra não ponderada pelo total de alertas de cada smell.

## Por smell

| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |
|---|---|---|---|---|---|
| sec_def_admin | 5 | 2 | 3 | 0.40 | 0.12–0.77 |
| sec_empty_pass | 1 | 1 | 0 | 1.00 | 0.21–1.00 |
| sec_hard_pass | 5 | 5 | 0 | 1.00 | 0.57–1.00 |
| sec_hard_secr | 5 | 2 | 3 | 0.40 | 0.12–0.77 |
| sec_hard_user | 10 | 9 | 1 | 0.90 | 0.60–0.98 |
| sec_https | 10 | 10 | 0 | 1.00 | 0.72–1.00 |
| sec_invalid_bind | 10 | 4 | 6 | 0.40 | 0.17–0.69 |
| sec_susp_comm | 10 | 3 | 7 | 0.30 | 0.11–0.60 |
| sec_weak_crypt | 10 | 0 | 10 | 0.00 | 0.00–0.28 |
| Hard-coded secret (artigo) = hard_secr+hard_pass+hard_user | 20 | 16 | 4 | 0.80 | 0.58–0.92 |

## Por tipo de repo

| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |
|---|---|---|---|---|---|
| ctf-inseguro | 6 | 2 | 4 | 0.33 | 0.10–0.70 |
| exemplo-tutorial | 54 | 31 | 23 | 0.57 | 0.44–0.70 |
| producao | 6 | 3 | 3 | 0.50 | 0.19–0.81 |

## sec_https: com e sem atributo ausente

| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |
|---|---|---|---|---|---|
| com atributo ausente (todos) | 10 | 10 | 0 | 1.00 | 0.72–1.00 |
| sem atributo ausente (só uso de http://) | 5 | 5 | 0 | 1.00 | 0.57–1.00 |
| só atributo ausente (https_only) | 5 | 5 | 0 | 1.00 | 0.57–1.00 |

## sec_hard_user: com e sem usuário padrão de SO

| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |
|---|---|---|---|---|---|
| com usuário padrão (todos) | 10 | 9 | 1 | 0.90 | 0.60–0.98 |
| sem usuário padrão de SO | 4 | 3 | 1 | 0.75 | 0.30–0.95 |
| só usuário padrão de SO (ubuntu, ec2-user, Administrator) | 6 | 6 | 0 | 1.00 | 0.61–1.00 |

## Geral

| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |
|---|---|---|---|---|---|
| todos os alertas validados | 66 | 36 | 30 | 0.55 | 0.43–0.66 |
