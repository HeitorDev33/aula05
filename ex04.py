# teste 5 numeros e verifique se é par ou impar
for i in range(1,6):
    a = int(input(f"Escolha o {i}º número: "))
    if a %2==0:
        print(f"{a} é par")
    else:
        print(f"{a} é ímpar")