# turma do item 1 (troque pela sua)

turma = [
    {"nome": "Ana", "curso": "TDS", "materias": ["Python", "Redes"]},
    {"nome": "Bruno", "curso": "SER", "materias": ["Redes", "Web"]},
    {"nome": "Carla", "curso": "TDS", "materias": ["Python", "Banco"]},
    {"nome": "Diego", "curso": "SER", "materias": ["Web", "Redes"]},
]

# 2. Set cursos com for e add
cursos = set()

for aluno in turma:
    cursos.add(aluno["curso"])

# 3. Set materias com as matérias preferidas
materias = set()

for aluno in turma:
    for materia in aluno["materias"]:
        materias.add(materia)

# 4. Tira uma matéria com discard
materias.discard("Banco")

# 5. Compara dois sets com |, & e -
grupo_a = set(turma[0]["materias"])
grupo_b = set(turma[1]["materias"])

print("Cursos:", cursos)
print("Matérias:", materias)
print("Juntos:", grupo_a | grupo_b)
print("Em comum:", grupo_a & grupo_b)
print("Só no grupo A:", grupo_a - grupo_b)