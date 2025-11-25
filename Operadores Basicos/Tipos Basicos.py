from operator import truediv

inteiro = 10 #(numero inteiro = int)
decimal = 10.5 #(numero real = float)
numero_complexo = 3 + 4j #(numero complexo)

print(inteiro, decimal, numero_complexo)
print(f"Tipos: {type(inteiro)}, {type(decimal)}, {type(numero_complexo)}")


#texto

Texto = "olá, Mundo"
print(Texto)
print(f"Tipo: {type(Texto)}")

#booleano

verdadeiro = True
falso = False

print(verdadeiro, falso)
print(f"Tipo: {type(verdadeiro)}, {type(falso)}")


# coleçoes

lista = [1, 2, 3] # (list - lista mutavel)
tupla = (1, 2, 3) # (tupla - tupla imutavel)
dicionario = {"nome","Marcos"} #dict (dicionario)
conjunto = {1,2,3}  # set (conjunto)
print(lista, tupla, dicionario, conjunto)
print(f"Tpos: {type(lista)}, {type(tupla)}, {type(dicionario)}, {type(conjunto)}")

