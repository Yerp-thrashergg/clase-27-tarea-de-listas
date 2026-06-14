lista_estudiantes = []
while True:
    print("\n" + "=== GESTIÓN DE ESTUDIANTES ===")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Mostrar estudiantes")
    print("5. Salir")
    print("==============================")
    while True:
            opcion = input("Seleccione una opción (1-5):\n>")
            if opcion in ("1","2","3","4","5"):
                break
            else:
                print("¡ERROR! Por favor, ingrese un número válido del 1 al 5.")
    if opcion == "1":
        while True:
            nuevo_estudiante = input("\nIngrese el nombre del estudiante: ").strip().title()
            if len(nuevo_estudiante) >= 3 and not (" ") in nuevo_estudiante:
                break
            else:
                print ("¡ERROR! Por favor ingrese un nombre válido y sin espacios.")
        lista_estudiantes.append(nuevo_estudiante)
             