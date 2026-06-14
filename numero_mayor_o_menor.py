intro  = """
=============
Identificador 
     de
   número
============="""
print (intro.center(30).upper())
lista_de_numeros = []
for i in range (8):
    numero = int(input(f"\n{i+1}. Por favor ingrese un número entero positivo:\n>"))
    lista_de_numeros.append(numero)