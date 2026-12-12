#!/usr/bin/env python3
"""Teste de prova do monitor de interação. Rode: python3 testar_monitor.py"""
from monitor_interacao import comparar, totais, validar_foto

BASE = {"repos": {
    "fortaleza-criptografia": {"stars": 1, "forks": 0, "open_issues": 0},
    "calculadora-buraco-negro": {"stars": 0, "forks": 0, "open_issues": 0},
    "ghazwah.github.io": {"stars": 0, "forks": 1, "open_issues": 0},
}}

resultados = []
def prova(nome, condicao):
    resultados.append(condicao)
    print(f"{'✅' if condicao else '❌'} {nome}")

# 1. Sem mudança, sem alarme falso
prova("foto igual = nenhuma mudança", comparar(BASE, BASE) == [])

# 2. Estrela nova é detectada
depois = {"repos": {**BASE["repos"], "fortaleza-criptografia": {"stars": 3, "forks": 0, "open_issues": 0}}}
prova("estrela nova detectada (+2)", comparar(BASE, depois) == ["⭐ estrela(s) +2 em fortaleza-criptografia"])

# 3. Fork novo é detectado
depois = {"repos": {**BASE["repos"], "calculadora-buraco-negro": {"stars": 0, "forks": 1, "open_issues": 0}}}
prova("fork novo detectado", comparar(BASE, depois) == ["🍴 fork(s) +1 em calculadora-buraco-negro"])

# 4. Issue nova é detectada (alguém querendo interagir)
depois = {"repos": {**BASE["repos"], "fortaleza-criptografia": {"stars": 1, "forks": 0, "open_issues": 1}}}
prova("issue nova detectada", comparar(BASE, depois) == ["💬 issue(s) aberta(s) +1 em fortaleza-criptografia"])

# 5. Repositório novo entra no relatório
depois = {"repos": {**BASE["repos"], "monitor-interacao-github": {"stars": 0, "forks": 0, "open_issues": 0}}}
prova("repositório novo detectado", comparar(BASE, depois) == ["🆕 Repositório novo: monitor-interacao-github"])

# 6. Totais somam certo
prova("totais: 1 estrela, 1 fork, 0 issues", totais(BASE) == {"stars": 1, "forks": 1, "open_issues": 0})

# 7. Foto quebrada é recusada, não vira relatório errado
for quebrada in [{}, {"repos": {"x": {"stars": -1}}}, {"repos": {"x": {"stars": "muitas"}}}]:
    try:
        validar_foto(quebrada)
        prova(f"foto quebrada recusada: {quebrada}", False)
    except ValueError:
        prova(f"foto quebrada recusada: {quebrada}", True)

print(f"\n{sum(resultados)}/{len(resultados)} provas aprovadas")
raise SystemExit(0 if all(resultados) else 1)
