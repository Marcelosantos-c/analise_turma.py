# https://github.com/Marcelosantos-c/analise_turma.py.git
alunos = [
    {"matricula": 1, "nome": "Andreia", "nota_final": 8.2, "frequencia": 80.0, "status_matricula": "ativo"},
    {"matricula": 2, "nome": "Brendo", "nota_final": 7.5, "frequencia": 70.0, "status_matricula": "ativo"},
    {"matricula": 3, "nome": "Caitano", "nota_final": 9.1, "frequencia": 90.0, "status_matricula": "ativo"},
    {"matricula": 4, "nome": "Drica", "nota_final": 6.0, "frequencia": 85.0, "status_matricula": "inativo"},
    {"matricula": 5, "nome": "Eli", "nota_final": 8.7, "frequencia": 95.0, "status_matricula": "ativo"}
]

alunos_elegiveis = list(filter(
    lambda aluno: aluno["frequencia"] >= 75.0 and aluno["status_matricula"] == "ativo",
    alunos
))

alunos_com_bonus = list(map(
    lambda aluno: {
        **aluno,
        "nota_final": min(aluno["nota_final"] * 1.10, 10.0)
    },
    alunos_elegiveis
))

destaques = list(filter(
    lambda aluno: aluno["nota_final"] >= 9.0,
    alunos_com_bonus
))

print("Alunos Destaque:")
for aluno in destaques:
    print(f"{aluno['nome']} - Nota Final: {aluno['nota_final']:.2f}")