import random

cores = ["vermelho", "azul", "verde", "amarelo"]
numeros = [str(i) for i in range(10)]
especiais = ["+2", "bloqueio", "inverte"]


def criar_baralho():
    baralho = []

    for cor in cores:
        for numero in numeros:
            baralho.append({"cor": cor, "valor": numero})
        for especial in especiais:
            baralho.append({"cor": cor, "valor": especial})

    for _ in range(4):
        baralho.append({"cor": None, "valor": "coringa"})
        baralho.append({"cor": None, "valor": "+4"})

    random.shuffle(baralho)
    return baralho


def mostrar_carta(carta):
    if carta["cor"] is None:
        return f"[{carta['valor']}]"
    return f"[{carta['cor']} {carta['valor']}]"


def jogada_valida(carta_jogada, carta_mesa):
    if carta_jogada["valor"] in ["coringa", "+4"]:
        return True
    if carta_jogada["cor"] == carta_mesa["cor"]:
        return True
    if carta_jogada["valor"] == carta_mesa["valor"]:
        return True
    return False


def comprar_carta(baralho, mao_jogador):
    if baralho:
        mao_jogador.append(baralho.pop())
    else:
        print("O baralho acabou!")


def escolher_cor():
    while True:
        cor = input("Escolha uma cor (vermelho, azul, verde, amarelo): ").lower()
        if cor in cores:
            return cor
        print("Cor inválida. Tente novamente.")


def aplicar_efeito(carta, jogadores, indice_atual, baralho, sentido):
    proximo_pula = False

    if carta["valor"] == "+2":
        proximo = (indice_atual + sentido) % len(jogadores)
        for _ in range(2):
            comprar_carta(baralho, jogadores[proximo]["mao"])
        proximo_pula = True

    elif carta["valor"] == "bloqueio":
        proximo_pula = True

    elif carta["valor"] == "inverte":
        if len(jogadores) == 2:
            proximo_pula = True
        else:
            sentido *= -1

    elif carta["valor"] == "+4":
        proximo = (indice_atual + sentido) % len(jogadores)
        for _ in range(4):
            comprar_carta(baralho, jogadores[proximo]["mao"])
        proximo_pula = True

    return sentido, proximo_pula


def iniciar_jogo():
    baralho = criar_baralho()

    while True:
        qtd_jogadores = int(input("Quantos jogadores vão jogar? "))
        if qtd_jogadores >= 2:
            break
        print("O jogo precisa de pelo menos 2 jogadores.")

    jogadores = []

    for i in range(qtd_jogadores):
        nome = input(f"Nome do jogador {i + 1}: ")
        jogadores.append({"nome": nome, "mao": []})

    for _ in range(7):
        for jogador in jogadores:
            jogador["mao"].append(baralho.pop())

    carta_mesa = baralho.pop()

    while carta_mesa["valor"] in ["coringa", "+4"]:
        baralho.insert(0, carta_mesa)
        random.shuffle(baralho)
        carta_mesa = baralho.pop()

    indice_atual = 0
    sentido = 1

    while True:
        jogador = jogadores[indice_atual]

        print("\n" + "=" * 40)
        print(f"Carta na mesa: {mostrar_carta(carta_mesa)}")
        print(f"Turno de {jogador['nome']}")

        print("Sua mão:")
        for i, carta in enumerate(jogador["mao"]):
            print(f"{i} - {mostrar_carta(carta)}")

        print("D - Comprar carta")

        escolha = input("Escolha uma carta pelo índice ou D para comprar: ").strip().lower()

        if escolha == "d":
            comprar_carta(baralho, jogador["mao"])
            print("Você comprou uma carta.")
            indice_atual = (indice_atual + sentido) % len(jogadores)
            continue

        if not escolha.isdigit():
            print("Entrada inválida.")
            continue

        escolha = int(escolha)

        if escolha < 0 or escolha >= len(jogador["mao"]):
            print("Índice inválido.")
            continue

        carta_jogada = jogador["mao"][escolha]

        if not jogada_valida(carta_jogada, carta_mesa):
            print("Jogada inválida.")
            continue

        carta_jogada = jogador["mao"].pop(escolha)

        if carta_jogada["valor"] in ["coringa", "+4"]:
            nova_cor = escolher_cor()
            carta_jogada["cor"] = nova_cor

        carta_mesa = carta_jogada
        print(f"{jogador['nome']} jogou {mostrar_carta(carta_mesa)}")

        if len(jogador["mao"]) == 1:
            print(f"{jogador['nome']} gritou UNO!")

        if len(jogador["mao"]) == 0:
            print(f"{jogador['nome']} venceu o jogo!")
            break

        sentido, pula = aplicar_efeito(carta_mesa, jogadores, indice_atual, baralho, sentido)

        passos = 2 if pula else 1
        indice_atual = (indice_atual + passos * sentido) % len(jogadores)


iniciar_jogo()