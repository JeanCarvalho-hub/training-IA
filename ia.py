import json
import unicodedata
import re
import difflib
import random

ARQUIVO_CUMPRIMENTOS = "cumprimentos_respostas.json"

def carregar_cumprimentos():
    try:
        with open(ARQUIVO_CUMPRIMENTOS, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None

def salvar_cumprimentos(dados):
    with open(ARQUIVO_CUMPRIMENTOS, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

def limpar_texto(frase):
    nfkd = unicodedata.normalize('NFKD', frase)
    sem_acento = ''.join([c for c in nfkd if not unicodedata.combining(c)])
    fraseClean = re.sub(r"[^a-zA-Z0-9\s]", "", sem_acento)
    return fraseClean.lower().strip()

def encontrar_cumprimento(frase, cumprimentos):
    frase_limpa = limpar_texto(frase)
    for c in cumprimentos.keys():
        if difflib.SequenceMatcher(None, frase_limpa, c).ratio() > 0.5:
            return c
    return None

cumprimentos = carregar_cumprimentos()


while True:
    frase = input("Você: ")
    if frase.lower() == "sair":
        break

    cumprimento_encontrado = encontrar_cumprimento(frase, cumprimentos)

    if cumprimento_encontrado:
        resposta = random.choice(cumprimentos[cumprimento_encontrado])
        print(f"ValkirIA: {resposta}")

        add_mais = input("Quer ensinar outra resposta para esse cumprimento? (s/n) ").lower()
        if add_mais == "s":
            nova_resposta = input("Digite a nova resposta: ")
            if nova_resposta not in cumprimentos[cumprimento_encontrado]:
                cumprimentos[cumprimento_encontrado].append(nova_resposta)
                salvar_cumprimentos(cumprimentos)
                print("ValkirIA: Resposta adicionada!")
            else:
                print("ValkirIA: Já conheço essa resposta.")
    else:
        resp = input("Isso é um cumprimento? (s/n) ").lower()
        if resp == "s":
            novo_cumprimento = limpar_texto(frase)
            nova_resposta = input("Como devo responder a isso? ")
            cumprimentos[novo_cumprimento] = [nova_resposta]
            salvar_cumprimentos(cumprimentos)
            print("ValkirIA: Entendi! Vou lembrar disso.")
        else:   
            print("ValkirIA: Ok, não vou considerar isso um cumprimento.")

print("Encerrando...")
