#!/usr/bin/env python3
"""Monitor de interação do GitHub — Luciano47.

Compara duas fotos (snapshots) dos repositórios e mostra o que mudou:
estrelas novas, forks novos, issues abertas novas e repositórios novos.

Uso:
    # Tirar a foto de hoje (API pública do GitHub, sem senha):
    python3 monitor_interacao.py foto Luciano47 --salvar foto-hoje.json

    # Comparar com a foto anterior:
    python3 monitor_interacao.py comparar foto-ontem.json foto-hoje.json

Aberto para estudantes e universidades (licença MIT).
"""
import argparse
import json
import sys
import urllib.request

CAMPOS = ("stars", "forks", "open_issues")
ROTULOS = {"stars": "⭐ estrela(s)", "forks": "🍴 fork(s)", "open_issues": "💬 issue(s) aberta(s)"}


def validar_foto(dados):
    """Garante o formato {'repos': {nome: {stars, forks, open_issues}}}."""
    if not isinstance(dados, dict) or not isinstance(dados.get("repos"), dict):
        raise ValueError("foto inválida: falta o objeto 'repos'")
    for nome, info in dados["repos"].items():
        if not isinstance(info, dict):
            raise ValueError(f"foto inválida: repositório {nome!r} sem dados")
        for campo in CAMPOS:
            valor = info.get(campo, 0)
            if not isinstance(valor, int) or isinstance(valor, bool) or valor < 0:
                raise ValueError(f"foto inválida: {nome}.{campo} = {valor!r}")
    return dados


def comparar(antes, depois):
    """Retorna a lista de mudanças entre duas fotos, em português."""
    validar_foto(antes)
    validar_foto(depois)
    mudancas = []
    for nome in sorted(depois["repos"]):
        novo = depois["repos"][nome]
        velho = antes["repos"].get(nome)
        if velho is None:
            mudancas.append(f"🆕 Repositório novo: {nome}")
            continue
        for campo in CAMPOS:
            delta = novo.get(campo, 0) - velho.get(campo, 0)
            if delta > 0:
                mudancas.append(f"{ROTULOS[campo]} +{delta} em {nome}")
            elif delta < 0:
                mudancas.append(f"{ROTULOS[campo]} {delta} em {nome}")
    return mudancas


def totais(foto):
    validar_foto(foto)
    return {campo: sum(r.get(campo, 0) for r in foto["repos"].values()) for campo in CAMPOS}


def tirar_foto(usuario):
    """Busca os repositórios públicos na API do GitHub (sem token)."""
    repos = {}
    pagina = 1
    while True:
        url = f"https://api.github.com/users/{usuario}/repos?per_page=100&page={pagina}"
        pedido = urllib.request.Request(url, headers={"User-Agent": "monitor-interacao-luciano47"})
        with urllib.request.urlopen(pedido, timeout=30) as resposta:
            lote = json.load(resposta)
        if not lote:
            break
        for repo in lote:
            repos[repo["name"]] = {
                "stars": repo.get("stargazers_count", 0),
                "forks": repo.get("forks_count", 0),
                "open_issues": repo.get("open_issues_count", 0),
            }
        pagina += 1
    return {"usuario": usuario, "repos": repos}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Monitor de interação do GitHub")
    sub = parser.add_subparsers(dest="comando", required=True)

    p_foto = sub.add_parser("foto", help="tira a foto de hoje dos repositórios")
    p_foto.add_argument("usuario")
    p_foto.add_argument("--salvar", required=True, help="arquivo JSON da foto")

    p_comp = sub.add_parser("comparar", help="compara duas fotos")
    p_comp.add_argument("antes")
    p_comp.add_argument("depois")

    args = parser.parse_args(argv)
    try:
        if args.comando == "foto":
            foto = tirar_foto(args.usuario)
            with open(args.salvar, "w", encoding="utf-8") as f:
                json.dump(foto, f, ensure_ascii=False, indent=2)
            t = totais(foto)
            print(f"Foto salva em {args.salvar}: {len(foto['repos'])} repositórios, "
                  f"{t['stars']} estrelas, {t['forks']} forks, {t['open_issues']} issues abertas.")
        else:
            with open(args.antes, encoding="utf-8") as f:
                antes = json.load(f)
            with open(args.depois, encoding="utf-8") as f:
                depois = json.load(f)
            mudancas = comparar(antes, depois)
            if mudancas:
                print("Interação nova detectada 👀")
                for m in mudancas:
                    print(f"- {m}")
            else:
                print("Nenhuma interação nova desde a última foto.")
    except (OSError, ValueError, json.JSONDecodeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
