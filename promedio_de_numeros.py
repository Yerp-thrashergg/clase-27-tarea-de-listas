notas = []
bienvenida = "===calculadora de promedios==="
print (bienvenida.center(30).upper())
for i in range (5):
    while True:
        try:
            nota = float(input(f"\nPor favor ingrese número {i+1}:\n>"))
            if nota > 0:
                break
            else:
                print("\n¡ERROR! Por favor ingresa un número válido. ")
        except ValueError:
            print ("\n¡ERROR! Por favor ingresa un número entero o decimal.")
    notas.append(nota)
suma = sum(notas)
if suma % 1 == 0:
    print (f"Suma: {int(suma)}")
else:
    print(f"Suma: {suma}")
promedio = suma / 5
if promedio % 1 == 0:
    print (f"Promedio: {int(promedio)}")
else:
    print(f"Promedio: {promedio:.2f}")