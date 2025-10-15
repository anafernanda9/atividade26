# Peça a média final de um aluno e exiba o resultado conforme as regras: média ≥ 7 → 
# “Aprovado”, média entre 5 e 6.9 → “Recuperação”, média < 5 → “Reprovado.”

media= float(input(" digite sua media final "))
if media>=7: 
    print("Aprovado")
elif media < 5 and 6.9: 
    print("Recuperação")
else: media < 5 
print("Reprovado")
