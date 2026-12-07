#!/usr/bin/env python3
"""E3: proposta de rótulos VP/FP para a amostra de validação (results/e3/validacao-glitch.csv).

Rótulos propostos pelo Claude, a revisar pela autora (coluna `revisado`, vazia aqui). Critério: definições
do artigo original (topo de validacao-glitch.md), ao pé da letra, mais as regras extras da autora:
  - hard_secr/hard_pass: VP se o valor literal é segredo/senha (mesmo de exemplo); FP se variável,
    string vazia ou nome de recurso.
  - hard_user: VP se há nome de usuário literal.
  - susp_comm: VP só com indicação de defeito/pendência (TODO, FIXME, HACK, bug); FP se só link ou
    comentário comum.
  - weak_crypt: FP quando MD5/SHA-1 não é usado para segurança (ex.: filemd5 para etag).
  - invalid_bind: VP quando 0.0.0.0 é atribuído a serviço ou regra de rede.
  - Dúvida real: justificativa começa com "dúvida:" e vp_fp fica vazio.
Decisões da revisão da autora (substituem as dúvidas e a proposta inicial):
  - https em recurso sem https_only = VP ("configuração aceita HTTP sem TLS"); marcados com
    criterio_https=atributo_ausente para reportar a precisão do https com e sem eles.
  - invalid_bind em regra de egress = FP ("regra de saída, não expõe o serviço").
  - #63 = FP (a linha apontada é a lista except, de bloqueio).
  - def_admin: leitura estrita (só usuário padrão do sistema é VP).
  - hard_user com usuário padrão de SO (ubuntu, ec2-user, Administrator) segue VP; marcados com
    criterio_user=usuario_padrao para citar a precisão sem eles na discussão.
Só preenche vp_fp/justificativa e acrescenta `criterio_https`, `criterio_user` e `revisado`; não mexe nas outras colunas (mascaramento preservado).
Não sobrescreve linhas já marcadas revisado=sim.
Uso: python3 scripts/e3-propor-rotulos.py   (da raiz do projeto)
"""
import csv
import io

PATH = 'results/e3/validacao-glitch.csv'
D = 'dúvida: '
HTTPS_RECURSO = ('VP', 'configuração aceita HTTP sem TLS (https_only ausente)')
HTTPS_ATRIBUTO_AUSENTE = {3, 26, 30, 40, 61}
EGRESS = ('FP', 'regra de saída, não expõe o serviço')
USUARIO_PADRAO = {15, 27, 28, 50, 51, 55}  # hard_user: ec2-user, ubuntu (x4), Administrator

ROTULOS = {
    # sec_hard_secr
    25: ('VP', 'client_secret com valor literal de 35 caracteres (cara de segredo real do Azure)'),
    39: ('FP', 'client_certificate = "" (string vazia)'),
    46: ('FP', 'creation_token do EFS é token de idempotência e o valor é nome de recurso, não segredo'),
    47: ('VP', 'token do provider PagerDuty com valor literal'),
    66: ('FP', 'api_token = "" (string vazia)'),
    # sec_hard_pass
    1: ('VP', 'password literal de usuário do Azure AD'),
    11: ('VP', 'db_password literal em locals'),
    38: ('VP', 'admin_password literal da VM'),
    60: ('VP', 'db_password literal (perfil de demo, mas é senha literal)'),
    62: ('VP', 'ldap_bindpassword literal ("admin")'),
    # sec_empty_pass
    10: ('VP', 'password = "" no provider (string de tamanho zero)'),
    # sec_hard_user
    6: ('VP', 'admin_username literal ("houssem")'),
    15: ('VP', 'user literal ("ec2-user") na conexão SSH'),
    17: ('VP', 'admin_username literal ("adminuser")'),
    27: ('VP', 'user literal ("ubuntu") na conexão SSH'),
    28: ('VP', 'user literal ("ubuntu") na conexão SSH'),
    42: ('VP', 'db_username literal ("tsb")'),
    44: ('FP', 'username = "" (string vazia, sem nome de usuário)'),
    50: ('VP', 'user literal ("ubuntu") na conexão SSH'),
    51: ('VP', 'user literal ("ubuntu") no nó do RKE'),
    55: ('VP', 'user literal ("Administrator") na conexão WinRM'),
    # sec_def_admin ("specifying default users")
    21: ('FP', 'psqladmin é nome escolhido pelo autor, não usuário padrão do sistema (só contém "admin")'),
    32: ('FP', 'adminuser é nome escolhido pelo autor, não usuário padrão do sistema (só contém "admin")'),
    35: ('VP', 'Administrator é o usuário padrão do Windows'),
    43: ('FP', 'sqladmin é rótulo do administrador do Azure AD, não usuário padrão do sistema'),
    59: ('VP', 'Administrator é o usuário padrão do Windows'),
    # sec_susp_comm
    2: ('FP', 'só link para issue (abre bloco de código comentado)'),
    8: ('VP', 'TODO indicando limitação: só funciona se os serviços já foram implantados'),
    13: ('FP', 'comentário comum (título de seção)'),
    16: ('VP', 'TODO de pendência: migrar para RBAC e remover role'),
    18: ('FP', 'comentário comum (explica configuração de hyperthreading)'),
    23: ('FP', 'código comentado, sem indicação de defeito ou pendência'),
    33: ('FP', 'comentário comum (título de seção)'),
    48: ('FP', 'código comentado (parâmetros de CloudFormation), sem indicação de defeito ou pendência'),
    49: ('VP', 'TODO de pendência de segurança: "todo lock this down" em resources = "*"'),
    56: ('FP', 'só link para issue (abre bloco comentado)'),
    # sec_weak_crypt
    5: ('FP', 'md5 usado como etag do objeto S3, não para segurança'),
    7: ('FP', 'filemd5 usado como etag do objeto S3, não para segurança'),
    9: ('FP', 'filemd5 usado como etag do objeto S3, não para segurança'),
    14: ('FP', 'filemd5 usado como etag do objeto S3, não para segurança'),
    19: ('FP', 'filemd5 num output (demonstração da função), não para segurança'),
    20: ('FP', 'md5 do conteúdo como trigger de null_resource (detectar mudança), não para segurança'),
    31: ('FP', 'md5 usado como etag do objeto S3, não para segurança'),
    37: ('FP', 'filemd5 numa tag (detectar mudança), não para segurança'),
    45: ('FP', 'md5 usado como etag do objeto S3, não para segurança'),
    53: ('FP', 'md5 do conteúdo como trigger de null_resource (detectar mudança), não para segurança'),
    # sec_https
    3: HTTPS_RECURSO,
    4: ('VP', 'data "http" busca URL http:// (sem TLS)'),
    12: ('VP', 'URL http:// com segredo na query string'),
    22: ('VP', 'data "http" busca URL http:// (sem TLS)'),
    24: ('VP', 'URL http:// com segredo na query string'),
    26: HTTPS_RECURSO,
    30: HTTPS_RECURSO,
    40: HTTPS_RECURSO,
    54: ('VP', 'URL http:// do Elasticsearch (interna ao cluster, mas sem TLS)'),
    61: HTTPS_RECURSO,
    # sec_invalid_bind
    29: ('VP', 'regra de security group com cidr 0.0.0.0/0'),
    34: ('VP', 'regra de firewall do Azure SQL com start/end 0.0.0.0 (no Azure significa liberar serviços do Azure)'),
    36: EGRESS,  # egress de security group com 0.0.0.0/0
    41: ('FP', 'rota padrão (0.0.0.0/0 para NAT) em route table, não serviço nem regra de acesso'),
    52: EGRESS,  # egress de security group com 0.0.0.0/0
    57: EGRESS,  # egress de security group com 0.0.0.0/0
    58: ('FP', 'rota padrão (0.0.0.0/0 para internet gateway) em route table, não serviço nem regra de acesso'),
    63: ('FP', 'a linha apontada é a lista except da network policy (exceção de bloqueio), não liberação de 0.0.0.0'),
    64: ('VP', 'ingress 443 de 0.0.0.0/0 em security group'),
    65: ('VP', 'firewall do GCP com ingress de 0.0.0.0/0'),
}


def main():
    raw = open(PATH, encoding='utf-8', newline='').read()
    rows = list(csv.DictReader(io.StringIO(raw)))
    ids = {int(r['id_validacao']) for r in rows}
    assert ids == set(ROTULOS), f'ids sem rótulo: {ids - set(ROTULOS)}; sobrando: {set(ROTULOS) - ids}'
    for r in rows:
        r.setdefault('revisado', '')
        if r.get('revisado') == 'sim':
            continue
        r['vp_fp'], r['justificativa'] = ROTULOS[int(r['id_validacao'])]
    for r in rows:
        r['criterio_https'] = 'atributo_ausente' if int(r['id_validacao']) in HTTPS_ATRIBUTO_AUSENTE else ''
        r['criterio_user'] = 'usuario_padrao' if int(r['id_validacao']) in USUARIO_PADRAO else ''
        r['revisado'] = r.pop('revisado', '') or ''   # revisado sempre na última coluna
    campos = list(rows[0].keys())
    with open(PATH, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(rows)
    from collections import Counter
    print('rótulos:', dict(Counter(r['vp_fp'] or 'dúvida' for r in rows)))


if __name__ == '__main__':
    main()
