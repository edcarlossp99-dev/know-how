(Comando criado para conciliar conta clientes da empresa 233, resultado do valor positivo + valor negativo = zero) "valores iguais".

import pandas as pd
from itertools import combinations

# 1️⃣ Ler a planilha Excel
# Substitua "planilha.xlsx" pelo nome do seu arquivo Excel
df = pd.read_excel("planilha.xlsx")  

# 2️⃣ Pegar a coluna de valores
valores = df["VALOR"].tolist()  # Substitua "VALOR" pelo nome exato da sua coluna

# 3️⃣ Lista para armazenar combinações que somam zero
grupos_zero = []

# 4️⃣ Testar combinações de 2 até todos os valores
for r in range(2, len(valores)+1):
    for comb in combinations(enumerate(valores), r):
        soma = sum([v for i, v in comb])
        if abs(soma) < 0.01:  # tolerância de centavos
            indices = [i for i, v in comb]
            grupos_zero.append(indices)
            break  # parar no primeiro grupo válido
    if grupos_zero:
        break  # não testar combinações maiores se já achou uma

# 5️⃣ Criar coluna para marcar quais linhas usar
df["USAR"] = 0
if grupos_zero:
    for idx in grupos_zero[0]:
        df.at[idx, "USAR"] = 1

# 6️⃣ Salvar resultado em nova planilha
df.to_excel("planilha_conciliada.xlsx", index=False)
print("Planilha processada! Linhas que somam zero estão marcadas na coluna 'USAR'.")
print("Planilha processada! Verifique o arquivo planilha_conciliada.xlsx")
print("Linhas marcadas:", df[df["USAR"]==1])

Primeiro commit - script de conciliação
