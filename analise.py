import pandas as pd
import matplotlib.pyplot as plt

# Ler os dados
df = pd.read_csv('dados_demo.csv')

# Agrupar por corredor
perdas = df.groupby('Corridor')['Loss_Value'].sum().sort_values(ascending=False)

# Criar o gráfico
perdas.plot(kind='bar', color='orange')
plt.title('Prejuízo por Corredor - Justificação para Cantoneiras')
plt.ylabel('Valor em Euros (€)')
plt.show()