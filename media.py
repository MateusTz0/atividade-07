# Atividade 9 – Média de Notas
# Leia três notas de um aluno.
# Calcule e mostre a média final.

nota = [float(input('coloque o numero ')),      
float(input('coloque o numero ')), 
float(input('coloque o numero '))
]
media = sum(nota) / len(nota)
print(media)