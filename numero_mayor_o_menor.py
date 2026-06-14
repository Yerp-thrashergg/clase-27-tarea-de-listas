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
    if numero > mayor:
        mayor = numero
    elif numero < menor:
        menor = numero

print (mayor)
print (menor)