#Ejercicio 4 — “Escape Room: La Bóveda”

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
racha_forzar = 0 

nombre = input("Nombre del agente: ")
while not nombre.isalpha():
    print("Error: solo letras")
    nombre = input("Nombre del agente: ")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3:
        print("SISTEMA BLOQUEADO POR ALARMA")
        break

    print("\n--- ESTADO ---")
    print("Energía:", energia, "| Tiempo:", tiempo, "| Cerraduras:", cerraduras_abiertas, "| Alarma:", alarma)

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        print("Error")
        opcion = input("Opción: ")
    if opcion == "1":
        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            alarma = True
            print("Forzaste demasiado seguido! Se activó la alarma.")
            continue
        if energia < 40:
            num = input("Riesgo! Elige número 1-3: ")
            while not num.isdigit() or int(num) < 1 or int(num) > 3:
                num = input("Riesgo! Elige número 1-3: ")
            if num == "3":
                alarma = True
                print("Activaste la alarma!")

        if not alarma:
            cerraduras_abiertas += 1
            print("Abriste una cerradura!")

    elif opcion == "2":
        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando...")
        for i in range(4):
            codigo_parcial += "X"
            print("Progreso:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("Código completo! Se abrió una cerradura.")

    elif opcion == "3":
        tiempo -= 1
        racha_forzar = 0

        energia += 15
        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("Descansaste, pero la alarma te afectó (-10 energía extra)")
        else:
            print("Descansaste")

print("\n--- RESULTADO ---")

if cerraduras_abiertas == 3:
    print("VICTORIA! Abriste la bóveda")
elif energia <= 0 or tiempo <= 0:
    print("DERROTA: te quedaste sin recursos")
elif alarma and tiempo <= 3:
    print("DERROTA: sistema bloqueado por alarma")
else:
    print("FIN DEL JUEGO")