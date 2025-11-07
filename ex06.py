# teste 5 entradas de notas, prova1, prova2, prova3

for i in range(1,6):
    nome = input(f"{i}º Nome: ")
    p1 = float(input("Prova 01: "))
    p2 = float(input("Prova 01: "))
    p3 = float(input("Prova 01: "))
    media = (p1+p2+p3) / 3
    if media >= 7:
        sit = "Aprovado"
    elif media >= 5:
        sit = "Recuperação"
    else:
        sit = "Reprovado"

    print(f"Aluno: {i}")
    print(f"Nome:  {nome}")
    print(f"Aluno: {p1}")
    print(f"Aluno: {p2}")
    print(f"Aluno: {p3}")
    print(f"Média: {media}")
    print(f"Situação: {sit}")
    