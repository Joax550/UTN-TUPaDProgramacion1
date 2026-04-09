#Ejercicio 5 — “Escape Room:"La Arena del Gladiador"

nombre = input("Nombre del Gladiador: ")
while not nombre.isalpha() and nombre.replace(" ", "").isalpha() == False:
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
daño_base = 15
daño_enemigo = 12
enemigo = "Enemigo"

#EASTER EGG ZEUS
if nombre.lower() == "zeus":
    print("⚡ Poder divino activado")
    vida_jugador = 150
    daño_base = 30

#EASTER EGG GLADIADOR
elif nombre.lower() == "maximo decimo meridio":
    print("⚔️ El general ha regresado...")
    print("🗡️ 'Lo que hacemos en vida, tiene su eco en la eternidad'")
    enemigo = "Cómodo"
    vida_jugador = 125
    vida_enemigo = 110
    daño_base = 20
    daño_enemigo = 15

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    print(f"\n{nombre} (HP: {vida_jugador}) vs {enemigo} (HP: {vida_enemigo}) | Pociones: {pociones}")
    
    print("\n1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")

    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error: Ingrese un número válido.")
        opcion = input("Opción: ")

    if opcion == "1":
        if vida_jugador == 1:
            daño = daño_base * 3
            print("🔥ÚLTIMO ALIENTO ACTIVADO🔥")
        elif vida_enemigo < 20:
            daño = daño_base * 1.5
            print("¡Golpe crítico!")
        else:
            daño = daño_base

        vida_enemigo -= daño
        print(f"¡Atacaste a {enemigo} por {daño} de daño!")

    elif opcion == "2":
        print(">> ¡Inicias una ráfaga de golpes!")
        for i in range(3):
            vida_enemigo -= 5
            print("> Golpe conectado por 5 de daño")

    elif opcion == "3":
        if pociones > 0:
            vida_jugador += 30
            pociones -= 1
            print("Te curaste 30 HP")
        else:
            print("¡No quedan pociones!")
    if vida_enemigo > 0:
        vida_jugador -= daño_enemigo
        print(f"¡{enemigo} te atacó por {daño_enemigo} de daño!")


print("\n--- FIN DEL JUEGO ---")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")