# Monitor de Interação do GitHub 👀

Programa em Python que observa se alguém está interagindo com os seus
programas no GitHub: **estrelas novas, forks novos, issues abertas e
repositórios novos**, comparando a foto de hoje com a de ontem.

Nasceu do pedido do Luciano em 11/12/2026: *"observar se tem alguem
querendo interagir e usar os programa"*.

## Como rodar

```bash
# 1) Tirar a foto de hoje (API pública do GitHub, sem senha)
python3 monitor_interacao.py foto Luciano47 --salvar foto-hoje.json

# 2) Amanhã, tirar outra foto e comparar
python3 monitor_interacao.py foto Luciano47 --salvar foto-amanha.json
python3 monitor_interacao.py comparar foto-hoje.json foto-amanha.json
```

Saída de exemplo:

```
Interação nova detectada 👀
- ⭐ estrela(s) +2 em fortaleza-criptografia
- 💬 issue(s) aberta(s) +1 em calculadora-buraco-negro
```

Se nada mudou, ele diz exatamente isso — sem alarme falso. Foto quebrada
ou com número negativo é recusada com erro claro, nunca vira relatório errado.

## Teste de prova

```bash
python3 testar_monitor.py
```

Prova 9/9: foto igual sem mudança, estrela/fork/issue/repositório novo
detectados, totais certos e fotos quebradas recusadas.

## Aberto para estudantes e universidades 🎓

Este projeto é aberto para estudantes e universidades: use em aulas,
trabalhos e pesquisas sob a licença MIT. Issues e pull requests são
bem-vindos — é justamente interação que este programa monitora. 😊

## Licença

MIT — veja o arquivo `LICENSE`.
