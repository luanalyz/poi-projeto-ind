# E2 — detecções por smell: GLITCH do artigo × GLITCH atual

Artigo: GLITCH-<tech>-oracle.csv do pacote de replicação (config improved.ini). Atual: commit 21db8c4 (v2.0.0), config padrão (configs/default.ini), `--smell-types security`, `--folder-strategy include-all`. Só contagens de detecções (sem precisão e recall).

## Ansible

| Smell (código) | Nome no artigo | Artigo | Atual | Diferença |
|---|---|---|---|---|
| `sec_def_admin` | Admin by default | 7 | 7 | +0 |
| `sec_empty_pass` | Empty password | 1 | 1 | +0 |
| `sec_hard_pass` | Hard-coded secret (password) | 5 | 4 | -1 |
| `sec_hard_secr` | Hard-coded secret | 19 | 3 | -16 |
| `sec_hard_user` | Hard-coded secret (user) | 11 | 11 | +0 |
| `sec_https` | Use of HTTP without SSL/TLS | 21 | 21 | +0 |
| `sec_invalid_bind` | Unrestricted IP Address | 1 | 1 | +0 |
| `sec_no_int_check` | No integrity check | 1 | 1 | +0 |
| `sec_susp_comm` | Suspicious comment | 8 | 8 | +0 |
| `sec_weak_crypt` | Use of weak cryptography algorithms | 0 | 1 | +1 |
| **TOTAL** |  | 74 | 58 | -16 |

## Chef

| Smell (código) | Nome no artigo | Artigo | Atual | Diferença |
|---|---|---|---|---|
| `sec_def_admin` | Admin by default | 16 | 15 | -1 |
| `sec_empty_pass` | Empty password | 3 | 3 | +0 |
| `sec_hard_pass` | Hard-coded secret (password) | 5 | 2 | -3 |
| `sec_hard_secr` | Hard-coded secret | 46 | 5 | -41 |
| `sec_hard_user` | Hard-coded secret (user) | 35 | 35 | +0 |
| `sec_https` | Use of HTTP without SSL/TLS | 17 | 17 | +0 |
| `sec_invalid_bind` | Unrestricted IP Address | 7 | 7 | +0 |
| `sec_no_default_switch` | Missing Default in Case Statement | 19 | 20 | +1 |
| `sec_no_int_check` | No integrity check | 6 | 6 | +0 |
| `sec_susp_comm` | Suspicious comment | 10 | 10 | +0 |
| `sec_weak_crypt` | Use of weak cryptography algorithms | 2 | 2 | +0 |
| **TOTAL** |  | 166 | 122 | -44 |

## Puppet

| Smell (código) | Nome no artigo | Artigo | Atual | Diferença |
|---|---|---|---|---|
| `sec_def_admin` | Admin by default | 16 | 14 | -2 |
| `sec_empty_pass` | Empty password | 5 | 5 | +0 |
| `sec_hard_pass` | Hard-coded secret (password) | 14 | 8 | -6 |
| `sec_hard_secr` | Hard-coded secret | 66 | 14 | -52 |
| `sec_hard_user` | Hard-coded secret (user) | 37 | 29 | -8 |
| `sec_https` | Use of HTTP without SSL/TLS | 11 | 11 | +0 |
| `sec_invalid_bind` | Unrestricted IP Address | 6 | 6 | +0 |
| `sec_no_default_switch` | Missing Default in Case Statement | 12 | 12 | +0 |
| `sec_no_int_check` | No integrity check | 0 | 0 | +0 |
| `sec_susp_comm` | Suspicious comment | 23 | 23 | +0 |
| `sec_weak_crypt` | Use of weak cryptography algorithms | 7 | 7 | +0 |
| **TOTAL** |  | 197 | 129 | -68 |

## Observações (detalhes no NOTES.md, seção E2)

- `sec_hard_secr`: a versão do artigo emitia hard_secr também em cada local com hard_pass/hard_user (Ansible 16 de 19, Chef 40 de 46, Puppet 51 de 66); a atual não duplica. É a maior parte da queda do total.
- Valores vazios (`password: ''`) e expressões/booleanos (`'True'`, `pick(...)`) não viram mais hard_pass/hard_user na versão atual (a config padrão tem `null_values = ["nil", ""]`).
- Algumas detecções mudaram de linha (ex.: invalid_bind no Puppet, 81 → 84); a contagem por smell não depende disso.
- Arquivos não analisados pela versão atual: Ansible 1 (vars só com expressão Jinja); Puppet 2 (arquivos C# e Haskell com extensão .pp no oráculo); Chef 0.
