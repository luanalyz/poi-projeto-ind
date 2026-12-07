#!/usr/bin/env python3
"""E3: mapeamento Checkov → GLITCH (só correspondência direta) e tabela de sobreposição.

Mapeamento: regras por palavra-chave no nome do check do Checkov (check_name), em ordem; a primeira que
casa decide. Conservador: o que não tem correspondência direta com um smell do GLITCH fica sem mapeamento
e fora da sobreposição. Um check pode mapear para mais de um smell quando o GLITCH tem dois smells para o
mesmo problema (ex.: 0.0.0.0/0 → sec_network_security_rules e sec_invalid_bind). PROPOSTA a revisar.

Sobreposição: um alerta do GLITCH (repo, arquivo, linha L, smell S) coincide com o Checkov se existe alerta
do Checkov no mesmo repo e arquivo, com L dentro do intervalo de linhas do recurso, e regra mapeada para S.
A recíproca vale para os alertas do Checkov. Contagens por "local" = (repo, arquivo, linha, regra) distintos
(o Checkov repete o mesmo código por instância de count/for_each/módulo).
Escopos: 'todos' e 'sem_exemplo_teste' (exclui arquivos em pastas de exemplo/teste).

Saídas: results/e3/mapeamento-checkov-glitch.csv, results/e3/sobreposicao.csv, results/e3/sobreposicao.md
Uso: python3 scripts/e3-mapeamento.py   (da raiz do projeto)
"""
import csv
import re
from collections import Counter, defaultdict

# (regex no check_name em minúsculas, smells do GLITCH, critério). Ordem importa.
REGRAS = [
    (r'dnssec', ['sec_dnssec'], 'DNSSEC'),
    (r'versioning', ['sec_versioning'], 'versionamento'),
    (r'replicat', ['sec_replication'], 'replicação entre regiões'),
    (r'\bwaf\b|web application firewall', ['sec_firewall_misconfig'], 'WAF'),
    (r'password policy|password.*(length|uppercase|lowercase|symbol|number|reuse|expire)',
     ['sec_weak_password_key_policy'], 'política de senha'),
    (r'route ?53 a record.*attached', ['sec_attached_resource'], 'registro A do Route53 com recurso anexado'),
    (r'hard[- ]?coded|hardcoded', ['sec_hard_secr'], 'segredo hard-coded'),
    (r'empty password', ['sec_empty_pass'], 'senha vazia'),
    (r'\bmd5\b|\bsha-?1\b|weak (cipher|crypto|algorithm)', ['sec_weak_crypt'], 'algoritmo criptográfico fraco'),
    (r'image tag|immutab|image scan', ['sec_integrity_policy'], 'integridade de imagem (tag imutável/scan)'),
    (r'\bkms\b|\bcmk\b|customer[- ]managed key|customer supplied encryption key|\bcsek\b|key rotation',
     ['sec_key_management'], 'chave gerenciada pelo cliente (KMS/CMK)'),
    # mesmo atributo que o GLITCH reporta como sec_key_management (block-project-ssh-keys)
    (r'project-wide ssh keys', ['sec_key_management'], 'block-project-ssh-keys (atributo igual ao do GLITCH)'),
    (r'\btls\b|\bssl\b', ['sec_ssl_tls_policy'], 'versão/política TLS/SSL'),
    (r'encrypt', ['sec_missing_encryption'], 'criptografia ausente'),
    (r'\blog(s|ging)?\b|audit|cloudtrail|flow log', ['sec_logging'], 'logging'),
    (r'\bhttps\b', ['sec_https'], 'HTTP sem TLS (exige HTTPS)'),
    (r'public ip', ['sec_public_ip'], 'IP público associado'),
    (r'publicly accessible|public access|public read|public write|anonymous|not public|is public',
     ['sec_access_control'], 'acesso público'),
    (r'0\.0\.0\.0|ingress from|unrestricted (ingress|access)|restricted from the internet',
     ['sec_network_security_rules', 'sec_invalid_bind'], 'regra de rede aberta (0.0.0.0/0)'),
    (r'description', ['sec_naming'], 'descrição em grupo/regra de segurança'),
    (r'authenticat|\bmfa\b|\bauth\b', ['sec_authentication'], 'autenticação'),
    (r'threat detection|alert|defender|security center|guardduty', ['sec_threats_detection_alerts'],
     'detecção de ameaças/alertas'),
    (r'iam polic.*(administrative privileges|"\*-\*")', ['sec_permission_iam_policies'],
     'política IAM com privilégio total'),
    (r'iam polic.*(write access|permissions management|exfiltration|privilege escalation|credentials exposure|'
     r'resource exposure|wildcard)', ['sec_sensitive_iam_action'], 'ação IAM sensível sem restrição'),
]
# Decisões da revisão das 20 regras com mais alertas (regra: mantém se a configuração do GLITCH,
# configs/terraform.ini, verifica o mesmo atributo que o check do Checkov). Sobrescrevem as palavras-chave.
REVISAO = {
    'CKV_AWS_338': (['sec_logging'], 'revisão: GLITCH verifica retention_in_days de aws_cloudwatch_log_group em sec_logging'),
    'CKV_AWS_163': ([], 'revisão: GLITCH verifica scan_on_push em missing_threats_detection_alerts, não em integrity_policy'),
    'CKV_AWS_382': (['sec_invalid_bind'], 'revisão: egress 0.0.0.0/0 só com sec_invalid_bind'),
    'CKV_AZURE_206': ([], 'revisão: replicação do Azure (tipo de redundância) não corresponde ao sec_replication (S3 entre regiões)'),
    'CKV_K8S_14': ([], 'revisão: sec_integrity_policy do GLITCH só verifica image_tag_mutability (ECR) e shielded VM (GCE), não a tag de imagem de container K8s'),
}
# As 20 regras mapeadas com mais alertas, revisadas pela autora (as demais seguem como proposta).
REVISADOS = {'CKV_K8S_14', 'CKV_AWS_23', 'CKV_AWS_144', 'CKV_AWS_158', 'CKV_AWS_18', 'CKV_AWS_338', 'CKV_AWS_145',
             'CKV_AWS_382', 'CKV2_AWS_6', 'CKV2_AZURE_1', 'CKV2_AZURE_47', 'CKV_AWS_21', 'CKV_AZURE_227',
             'CKV_AZURE_190', 'CKV_AZURE_206', 'CKV_AZURE_44', 'CKV_AZURE_59', 'CKV_AWS_136', 'CKV_AWS_163', 'CKV_AWS_8'}
NOMES = {}  # nome legível dos smells do GLITCH (preenchido a partir da descrição dos alertas)


def mapear(nome):
    low = nome.lower()
    for rx, smells, crit in REGRAS:
        if re.search(rx, low):
            return smells, crit
    return [], ''


def main():
    alertas = list(csv.DictReader(open('results/e3/alertas.csv')))
    ck = [a for a in alertas if a['ferramenta'] == 'checkov']
    gl = [a for a in alertas if a['ferramenta'] == 'glitch']
    for a in gl:
        if ' - ' in a['descricao'] and '(CWE' in a['descricao']:
            NOMES.setdefault(a['regra'], a['descricao'].split(' - ')[0])

    # mapeamento (só regras que apareceram)
    nomes_ck = {}
    for a in ck:
        nomes_ck[a['regra']] = a['nome_regra']
    cont_ck = Counter(a['regra'] for a in ck)
    mapa = {}
    linhas_map = []
    for rid in sorted(nomes_ck, key=lambda r: (-cont_ck[r], r)):
        smells, crit = REVISAO.get(rid) or mapear(nomes_ck[rid])
        mapa[rid] = smells
        linhas_map.append({'check_id': rid, 'check_name': nomes_ck[rid], 'n_alertas': cont_ck[rid],
                           'smells_glitch': '|'.join(smells), 'criterio': crit,
                           'revisado': 'sim' if rid in REVISADOS else ''})
    with open('results/e3/mapeamento-checkov-glitch.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['check_id', 'check_name', 'n_alertas', 'smells_glitch', 'criterio', 'revisado'])
        w.writeheader()
        w.writerows(linhas_map)

    # sobreposição
    linhas = []
    for escopo in ['todos', 'sem_exemplo_teste']:
        sel = (lambda a: True) if escopo == 'todos' else (lambda a: a['pasta_exemplo_teste'] == '')
        gls = [a for a in gl if sel(a)]
        cks = [a for a in ck if sel(a)]
        idx = defaultdict(list)  # (repo, arquivo, smell) -> [(ini, fim, alerta)]
        for a in cks:
            for s in mapa.get(a['regra'], []):
                idx[(a['repo'], a['arquivo'], s)].append((int(a['linha']), int(a['linha_fim']), a))
        smells = sorted({a['regra'] for a in gls} | {s for ss in mapa.values() for s in ss})
        for s in smells:
            g_s = [a for a in gls if a['regra'] == s]
            g_loc = {(a['repo'], a['arquivo'], a['linha'], s) for a in g_s}
            g_coinc = {(a['repo'], a['arquivo'], a['linha'], s) for a in g_s
                       if any(i <= int(a['linha']) <= f for i, f, _ in idx.get((a['repo'], a['arquivo'], s), []))}
            c_s = [a for a in cks if s in mapa.get(a['regra'], [])]
            c_loc = {(a['repo'], a['arquivo'], a['linha'], a['regra']) for a in c_s}
            c_coinc = set()
            for a in c_s:
                i, f = int(a['linha']), int(a['linha_fim'])
                if any(g['repo'] == a['repo'] and g['arquivo'] == a['arquivo'] and i <= int(g['linha']) <= f
                       for g in g_s):
                    c_coinc.add((a['repo'], a['arquivo'], a['linha'], a['regra']))
            mapeado = any(s in v for v in mapa.values())
            linhas.append({
                'escopo': escopo, 'smell_glitch': s, 'nome': NOMES.get(s, ''),
                'tem_correspondencia_checkov': 'sim' if mapeado else 'nao',
                'glitch_alertas': len(g_s), 'glitch_locais': len(g_loc),
                'glitch_locais_coincidentes': len(g_coinc) if mapeado else '',
                'pct_glitch_coincide': f'{100 * len(g_coinc) / len(g_loc):.1f}' if mapeado and g_loc else '',
                'checkov_alertas': len(c_s), 'checkov_locais': len(c_loc),
                'checkov_locais_coincidentes': len(c_coinc) if mapeado else '',
                'pct_checkov_coincide': f'{100 * len(c_coinc) / len(c_loc):.1f}' if mapeado and c_loc else '',
            })
    campos = list(linhas[0].keys())
    with open('results/e3/sobreposicao.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)

    nmap = sum(1 for r in linhas_map if r['smells_glitch'])
    amap = sum(r['n_alertas'] for r in linhas_map if r['smells_glitch'])
    md = ['# E3 — sobreposição GLITCH × Checkov', '',
          f'Mapeamento: {nmap} de {len(linhas_map)} regras do Checkov com correspondência '
          f'direta, cobrindo {amap} de {len(ck)} alertas do Checkov. As 20 regras com mais alertas foram revisadas '
          f'(coluna revisado); as demais são proposta. Ver mapeamento-checkov-glitch.csv.',
          'Local = (repo, arquivo, linha, regra) distintos. Coincide = mesmo repo e arquivo, linha do GLITCH dentro '
          'do intervalo do recurso do Checkov, regra do Checkov mapeada para o smell.', '']
    for escopo in ['todos', 'sem_exemplo_teste']:
        md += [f'## Escopo: {escopo}', '',
               '| Smell GLITCH | Corresp. | GLITCH locais | coincidem | % | Checkov locais | coincidem | % |',
               '|---|---|---|---|---|---|---|---|']
        for r in linhas:
            if r['escopo'] != escopo:
                continue
            md.append(f"| {r['smell_glitch']} | {r['tem_correspondencia_checkov']} | {r['glitch_locais']} | "
                      f"{r['glitch_locais_coincidentes']} | {r['pct_glitch_coincide']} | {r['checkov_locais']} | "
                      f"{r['checkov_locais_coincidentes']} | {r['pct_checkov_coincide']} |")
        md.append('')
    open('results/e3/sobreposicao.md', 'w').write('\n'.join(md))
    print('\n'.join(md))


if __name__ == '__main__':
    main()
