import random

excelente = 0
ruim = 0

for i in range(50):
    opiniao = random.randint(1, 3)

    if opiniao == 1:
        excelente += 1
    elif opiniao == 3:
        ruim += 1

print("\n--- RESULTADO DA PESQUISA ---")
print(f"Quantidade de EXCELENTE: {excelente}")
print(f"Quantidade de RUIM: {ruim}")