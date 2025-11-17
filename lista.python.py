
numeros = []

for a in range(15): 
    lista = f"digite o {a + 1}º número: "
    n = int(input(lista)) 
    numeros.append(n)

crescente = sorted(numeros)

pares = 0
impares = 0
for n in crescente:
    if n % 2 == 0:
        pares +=1
    else:
        impares +=1

print(f"Essa é sua lista em ordem crescente: {crescente}")

print(f"Essa lista tem {pares} números pares e {impares} números impares.")

input("Aperte a tecla enter para finalizar o programa")

# Pedro Henrique Nascimento Rodrigues 1ºD
