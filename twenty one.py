import random

print("Twenty one")

while True:
    baraja = [1,2,3,4,5,6,7,8,9,10,11]   # se reinicia en cada partida
    comienzo = input("Escriba 'comenzar' para jugar o 'salir' para terminar: ")

    if comienzo == "salir":
        break

    elif comienzo == "comenzar":
        print("Se reparten las cartas")

        jugador = []
        bot = []

        # Cartas del bot
        carta = random.choice(baraja)
        bot.append(carta)
        baraja.remove(carta)

        carta = random.choice(baraja)
        bot.append(carta)
        baraja.remove(carta)

        # Cartas del jugador
        carta = random.choice(baraja)
        jugador.append(carta)
        baraja.remove(carta)

        carta = random.choice(baraja)
        jugador.append(carta)
        baraja.remove(carta)

        print(f"El bot tiene un {bot[0]} y una carta boca abajo")
        print(f"Tenés {jugador[0]} y {jugador[1]}. Total = {sum(jugador)}")

        jugada = input("¿Alzar o quedarse?: ")

        if jugada == "alzar":
            carta = random.choice(baraja)
            jugador.append(carta)
            baraja.remove(carta)

            print(f"Alzaste un {carta}. Tenés {jugador} = {sum(jugador)}")

            if sum(jugador) > 21:
                print("Te pasaste de 21. Perdiste 😢")
            print(f"Empate 🤝 — Ambos con {sum(jugador)}\n")
        else:
            print(f"Perdiste 😢 — El bot tiene {sum(bot)} y vos {sum(jugador)}\n")
