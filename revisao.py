nome = "Lara"  #string
idade = 20  #int
nota = 9.8  #float
aprovado = True  #boolean

print(f"Nome: {nome}, Idade: {idade}, Nota: {nota}, Situação: {aprovado}")

x = 1
x = x + 2
x += 2

if nota > 6:
    print("Aprovado")
elif nota >= 4:
    print("Recuperação")
else:
    print("Reprovado")

for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")


soma = 0
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

soma = 0
while True:
    n = int(input("Digite um número: "))
    soma += n
    print("soma total: ", soma)
    if soma >= 100:
        break