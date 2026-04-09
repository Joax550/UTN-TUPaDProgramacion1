#Ejercicio 2 — “Acceso al Campus y Menú Seguro”

usuario_correcto = "alumno"
clave_correcta = "python123"
intentos = 0

while intentos < 3:
    usuario_ingresado = input("Ingrese su usuario: ")
    clave_ingresada = input("Ingrese su clave: ")

    if usuario_ingresado == usuario_correcto and clave_ingresada == clave_correcta:
        print("¡Bienvenido al campus virtual!")
        
        while True:
            print("\nMenú:")
            print("1. Ver estado de inscripción")
            print("2. Cambiar clave")
            print("3. Mostrar mensaje motivacional")
            print("4. Salir")
            
            opcion = input("Seleccione una opción (1-4): ")
            
            if opcion.isdigit() and 1 <= int(opcion) <= 4:
                opcion = int(opcion)
                
                if opcion == 1:
                    print("Estado de inscripción: Inscripto")
                elif opcion == 2:
                    nueva_clave = input("Ingrese la nueva clave (mínimo 6 caracteres): ")
                    if len(nueva_clave) >= 6:
                        clave_correcta = nueva_clave
                        print("Clave cambiada exitosamente.")
                    else:
                        print("La nueva clave debe tener al menos 6 caracteres.")
                elif opcion == 3:
                    print("El éxito no es definitivo, el fracaso no es fatal: lo que cuenta es el valor para continuar.")
                elif opcion == 4:
                    print("Saliendo del menú. ¡Hasta luego!")
                    break
            else:
                print("Opción inválida, por favor seleccione una opción entre 1 y 4.")
        break
    else:
        intentos += 1
        print(f"Credenciales incorrectas. Intento {intentos} de 3.")