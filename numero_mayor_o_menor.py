intro  = """
=============
Identificador 
     de
   número
============="""
print (intro.center(30).upper())
lista_de_numeros = []
for i in range (8):
    while True:
        try:
            numero = int(input(f"\n{i+1}. Por favor ingrese un número entero positivo:\n>"))
            if numero > 0:
                break
            else:
                print ("¡ERROR! Por favor ingrese un número entero positivo válido.")
        except ValueError:
            print ("¡ERROR! Por favor ingrese un número entero positivo válido.")
    lista_de_numeros.append(numero)
print(lista_de_numeros)
menor = lista_de_numeros[0]
mayor =  lista_de_numeros[0]
for n in lista_de_numeros:
    if n > mayor:
        mayor = n
    elif n < menor:
        menor = n
cantidad_elementos = len(lista_de_numeros)
print("\n" + "="*30)
print("        RESULTADOS        ")
print("="*30)
print(f"Lista completa:        {lista_de_numeros}")
print(f"Cantidad de elementos: {cantidad_elementos}")
print(f"Número MAYOR encontrado: {mayor}")
print(f"Número MENOR encontrado: {menor}")
print("="*30)