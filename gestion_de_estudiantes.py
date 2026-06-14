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
            nuevo_estudiante = input("\nIngrese el nombre del estudiante:\n>").strip().title()
            if len(nuevo_estudiante) >= 3 and not (" ") in nuevo_estudiante:
                break
            else:
                print ("¡ERROR! Por favor ingrese un nombre válido y sin espacios.")
        lista_estudiantes.append(nuevo_estudiante)
    elif opcion == "2":
        buscar = input("\nIngrese el nombre del estudiante a buscar:\n>").strip().title()
        if buscar in lista_estudiantes:
            print(f"¡Sí! El estudiante '{buscar}' se encuentra en el sistema.")
        else:
            print(f"El estudiante '{buscar}' NO está registrado.")
    elif opcion == "3":
        eliminar = input("\nIngrese el nombre del estudiante a eliminar: ").strip().title()
        if eliminar in lista_estudiantes:
            lista_estudiantes.remove(eliminar)
            print(f"¡Estudiante '{eliminar}' eliminado correctamente!")
        else:
            print(f"No se pudo eliminar: '{eliminar}' no existe en la lista.")
    elif opcion == "4":
        print("\n--- LISTA ACTUAL DE ESTUDIANTES ---")
        if len(lista_estudiantes) == 0:
            print("La lista está vacía actualmente.")
        else:
            for indice, estudiante in enumerate(lista_estudiantes):
                print(f"{indice + 1}. {estudiante}")
        print("-----------------------------------")
    elif opcion == "5":
        print("\n¡Gracias por usar el sistema de gestión! Saliendo...")
        break
    else:
        print("Opción inválida. Por favor, elija un número del 1 al 5.")