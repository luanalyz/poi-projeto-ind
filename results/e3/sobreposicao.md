# E3 — sobreposição GLITCH × Checkov

Mapeamento: 125 de 328 regras do Checkov com correspondência direta, cobrindo 781 de 2150 alertas do Checkov. As 20 regras com mais alertas foram revisadas (coluna revisado); as demais são proposta. Ver mapeamento-checkov-glitch.csv.
Local = (repo, arquivo, linha, regra) distintos. Coincide = mesmo repo e arquivo, linha do GLITCH dentro do intervalo do recurso do Checkov, regra do Checkov mapeada para o smell.

## Escopo: todos

| Smell GLITCH | Corresp. | GLITCH locais | coincidem | % | Checkov locais | coincidem | % |
|---|---|---|---|---|---|---|---|
| sec_access_control | sim | 61 | 27 | 44.3 | 97 | 31 | 32.0 |
| sec_attached_resource | sim | 15 | 1 | 6.7 | 1 | 1 | 100.0 |
| sec_authentication | sim | 13 | 8 | 61.5 | 25 | 10 | 40.0 |
| sec_def_admin | nao | 5 |  |  | 0 |  |  |
| sec_dnssec | sim | 3 | 2 | 66.7 | 3 | 2 | 66.7 |
| sec_empty_pass | nao | 1 |  |  | 0 |  |  |
| sec_firewall_misconfig | sim | 27 | 5 | 18.5 | 9 | 5 | 55.6 |
| sec_hard_pass | nao | 5 |  |  | 0 |  |  |
| sec_hard_secr | nao | 5 |  |  | 0 |  |  |
| sec_hard_user | nao | 32 |  |  | 0 |  |  |
| sec_https | sim | 19 | 10 | 52.6 | 12 | 10 | 83.3 |
| sec_integrity_policy | sim | 10 | 10 | 100.0 | 10 | 10 | 100.0 |
| sec_invalid_bind | sim | 96 | 53 | 55.2 | 58 | 45 | 77.6 |
| sec_key_management | sim | 94 | 72 | 76.6 | 127 | 77 | 60.6 |
| sec_logging | sim | 94 | 76 | 80.9 | 148 | 93 | 62.8 |
| sec_missing_encryption | sim | 81 | 20 | 24.7 | 73 | 21 | 28.8 |
| sec_naming | sim | 26 | 23 | 88.5 | 25 | 21 | 84.0 |
| sec_network_security_rules | sim | 38 | 4 | 10.5 | 38 | 6 | 15.8 |
| sec_permission_iam_policies | nao | 4 |  |  | 0 |  |  |
| sec_public_ip | sim | 15 | 15 | 100.0 | 32 | 15 | 46.9 |
| sec_replication | sim | 0 | 0 |  | 28 | 0 | 0.0 |
| sec_sensitive_iam_action | sim | 22 | 14 | 63.6 | 11 | 7 | 63.6 |
| sec_ssl_tls_policy | sim | 13 | 8 | 61.5 | 35 | 11 | 31.4 |
| sec_susp_comm | nao | 63 |  |  | 0 |  |  |
| sec_threats_detection_alerts | sim | 15 | 0 | 0.0 | 1 | 0 | 0.0 |
| sec_versioning | sim | 20 | 19 | 95.0 | 26 | 19 | 73.1 |
| sec_weak_crypt | nao | 11 |  |  | 0 |  |  |
| sec_weak_password_key_policy | nao | 7 |  |  | 0 |  |  |

## Escopo: sem_exemplo_teste

| Smell GLITCH | Corresp. | GLITCH locais | coincidem | % | Checkov locais | coincidem | % |
|---|---|---|---|---|---|---|---|
| sec_access_control | sim | 56 | 24 | 42.9 | 91 | 28 | 30.8 |
| sec_attached_resource | sim | 15 | 1 | 6.7 | 1 | 1 | 100.0 |
| sec_authentication | sim | 13 | 8 | 61.5 | 25 | 10 | 40.0 |
| sec_def_admin | nao | 5 |  |  | 0 |  |  |
| sec_dnssec | sim | 3 | 2 | 66.7 | 3 | 2 | 66.7 |
| sec_empty_pass | nao | 1 |  |  | 0 |  |  |
| sec_firewall_misconfig | sim | 24 | 5 | 20.8 | 9 | 5 | 55.6 |
| sec_hard_pass | nao | 5 |  |  | 0 |  |  |
| sec_hard_secr | nao | 5 |  |  | 0 |  |  |
| sec_hard_user | nao | 30 |  |  | 0 |  |  |
| sec_https | sim | 17 | 10 | 58.8 | 12 | 10 | 83.3 |
| sec_integrity_policy | sim | 10 | 10 | 100.0 | 10 | 10 | 100.0 |
| sec_invalid_bind | sim | 89 | 53 | 59.6 | 58 | 45 | 77.6 |
| sec_key_management | sim | 90 | 69 | 76.7 | 122 | 74 | 60.7 |
| sec_logging | sim | 87 | 72 | 82.8 | 143 | 88 | 61.5 |
| sec_missing_encryption | sim | 79 | 20 | 25.3 | 70 | 21 | 30.0 |
| sec_naming | sim | 26 | 23 | 88.5 | 25 | 21 | 84.0 |
| sec_network_security_rules | sim | 35 | 4 | 11.4 | 38 | 6 | 15.8 |
| sec_permission_iam_policies | nao | 4 |  |  | 0 |  |  |
| sec_public_ip | sim | 14 | 14 | 100.0 | 30 | 14 | 46.7 |
| sec_replication | sim | 0 | 0 |  | 26 | 0 | 0.0 |
| sec_sensitive_iam_action | sim | 22 | 14 | 63.6 | 11 | 7 | 63.6 |
| sec_ssl_tls_policy | sim | 13 | 8 | 61.5 | 34 | 11 | 32.4 |
| sec_susp_comm | nao | 52 |  |  | 0 |  |  |
| sec_threats_detection_alerts | sim | 15 | 0 | 0.0 | 1 | 0 | 0.0 |
| sec_versioning | sim | 18 | 17 | 94.4 | 24 | 17 | 70.8 |
| sec_weak_crypt | nao | 8 |  |  | 0 |  |  |
| sec_weak_password_key_policy | nao | 7 |  |  | 0 |  |  |
