memes = {
            "Sybau": "cala a boca tu é muito chato",
            "Ovelcion": "Não existe significado claro",
            }

duvida = input('Qual o meme?')
if duvida in memes.keys():
    print(memes[duvida])

else:
    print('Não esta na lista')
