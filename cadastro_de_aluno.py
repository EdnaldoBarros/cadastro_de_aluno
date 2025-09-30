def cadastrar_alunos():
    alunos = []

    for i in range(5):
        nome = input(f"Digite o nome do aluno {i+1}: ")
        nota = float(input(f"Digite a nota de {nome}: "))
        alunos.append((nome,nota))

        return alunos


def exibir_melhor_aluno(alunos):
    melhor_aluno = max(alunos, key=lambda x: x[1])
    print(f"\nO aluno com a maior nota é {melhor_aluno[0]} com nota {melhor_aluno[1]}.")

alunos = cadastrar_alunos()
exibir_melhor_aluno(alunos)