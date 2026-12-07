#!/usr/bin/env python3
"""E3: precisão estimada do GLITCH a partir da validação manual (results/e3/validacao-glitch.csv).

Só roda se TODAS as linhas tiverem revisado=sim e vp_fp em {VP, FP} (rótulos revisados pela autora).
Precisão = VP / (VP + FP), com intervalo de confiança de 95% de Wilson (z = 1,96).
Recortes:
  - por smell do GLITCH atual, mais a linha "Hard-coded secret (artigo)" = hard_secr + hard_pass + hard_user;
  - por tipo de repo (exemplo-tutorial, ctf-inseguro, producao);
  - sec_https com e sem os alertas de atributo ausente (criterio_https=atributo_ausente: web app sem https_only);
  - sec_hard_user com e sem usuário padrão de SO (criterio_user=usuario_padrao: ubuntu, ec2-user, Administrator);
  - geral.
Obs.: é a precisão da amostra (até 10 por smell); o "geral" e o "por tipo" não são ponderados pelo total de
alertas de cada smell.
Saídas: results/e3/precisao.csv e results/e3/precisao.md
Uso: python3 scripts/e3-precisao.py [caminho do csv]   (da raiz do projeto)
"""
import csv
import math
import sys

ENTRADA = sys.argv[1] if len(sys.argv) > 1 else 'results/e3/validacao-glitch.csv'
SAIDA = 'results/e3/precisao' if len(sys.argv) == 1 else None
Z = 1.96
HARD = {'sec_hard_secr', 'sec_hard_pass', 'sec_hard_user'}


def wilson(vp, n):
    if n == 0:
        return None, None
    p = vp / n
    den = 1 + Z * Z / n
    centro = (p + Z * Z / (2 * n)) / den
    meia = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return max(0.0, centro - meia), min(1.0, centro + meia)


def linha(recorte, grupo, rows):
    n = len(rows)
    vp = sum(r['vp_fp'] == 'VP' for r in rows)
    lo, hi = wilson(vp, n)
    return {'recorte': recorte, 'grupo': grupo, 'n': n, 'vp': vp, 'fp': n - vp,
            'precisao': round(vp / n, 3) if n else '', 'ic95_inf': round(lo, 3) if n else '',
            'ic95_sup': round(hi, 3) if n else ''}


def main():
    rows = list(csv.DictReader(open(ENTRADA, encoding='utf-8')))
    pend = [r['id_validacao'] for r in rows if r.get('revisado') != 'sim' or r['vp_fp'] not in ('VP', 'FP')]
    if pend:
        sys.exit(f'ERRO: {len(pend)} linhas sem revisado=sim ou sem VP/FP (ids: {", ".join(pend)}). '
                 'A precisão só é calculada com todos os rótulos revisados.')

    out = []
    for s in sorted({r['smell'] for r in rows}):
        out.append(linha('smell', s, [r for r in rows if r['smell'] == s]))
    out.append(linha('smell', 'Hard-coded secret (artigo) = hard_secr+hard_pass+hard_user',
                     [r for r in rows if r['smell'] in HARD]))
    for t in sorted({r['tipo_repo'] for r in rows}):
        out.append(linha('tipo_repo', t, [r for r in rows if r['tipo_repo'] == t]))
    https = [r for r in rows if r['smell'] == 'sec_https']
    out.append(linha('https', 'com atributo ausente (todos)', https))
    out.append(linha('https', 'sem atributo ausente (só uso de http://)',
                     [r for r in https if r.get('criterio_https') != 'atributo_ausente']))
    out.append(linha('https', 'só atributo ausente (https_only)',
                     [r for r in https if r.get('criterio_https') == 'atributo_ausente']))
    user = [r for r in rows if r['smell'] == 'sec_hard_user']
    out.append(linha('hard_user', 'com usuário padrão (todos)', user))
    out.append(linha('hard_user', 'sem usuário padrão de SO',
                     [r for r in user if r.get('criterio_user') != 'usuario_padrao']))
    out.append(linha('hard_user', 'só usuário padrão de SO (ubuntu, ec2-user, Administrator)',
                     [r for r in user if r.get('criterio_user') == 'usuario_padrao']))
    out.append(linha('geral', 'todos os alertas validados', rows))

    campos = list(out[0].keys())
    if SAIDA is None:  # modo teste: só imprime
        for o in out:
            print(o)
        return
    with open(SAIDA + '.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(out)
    md = ['# E3 — precisão estimada do GLITCH (validação manual)', '',
          f'{len(rows)} alertas validados (até 10 por smell, seed 2205), rótulos revisados pela autora. '
          'Precisão = VP/(VP+FP); IC de 95% de Wilson. Amostra não ponderada pelo total de alertas de cada smell.', '']
    for rec, tit in [('smell', 'Por smell'), ('tipo_repo', 'Por tipo de repo'),
                     ('https', 'sec_https: com e sem atributo ausente'),
                     ('hard_user', 'sec_hard_user: com e sem usuário padrão de SO'), ('geral', 'Geral')]:
        md += [f'## {tit}', '', '| Grupo | n | VP | FP | Precisão | IC 95% (Wilson) |', '|---|---|---|---|---|---|']
        for o in out:
            if o['recorte'] == rec:
                ic = f"{o['ic95_inf']:.2f}–{o['ic95_sup']:.2f}" if o['n'] else '—'
                pr = f"{o['precisao']:.2f}" if o['n'] else '—'
                md.append(f"| {o['grupo']} | {o['n']} | {o['vp']} | {o['fp']} | {pr} | {ic} |")
        md.append('')
    open(SAIDA + '.md', 'w', encoding='utf-8').write('\n'.join(md))
    print(f'precisão gravada em {SAIDA}.csv/.md')


if __name__ == '__main__':
    main()
