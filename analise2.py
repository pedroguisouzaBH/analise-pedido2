import pandas as pd
#df = dataframe.
#Por convenção df. é uma tabela completa, linhas e colunas.
#Ideia basica e criar variaveis para que possamos acessar os dados individualmente ou
#cruzar dados pertinentes.
df = pd.read_csv("dados/pedidos.csv")

todos_pedidos = len(df)
print(f'Total de pedidos: {todos_pedidos}')

clientes_unicos =df['cliente'].nunique()
print(f'Clientes Únicos: {clientes_unicos}')
#nunique = pega a lista percorre e conta quais nao se repetiram
pedido_status = df['status'].value_counts()
print('Status do pedido: ')
# Aqui precisa de for para que no print do resultado não venha colunas indesejadas!###
for status, quantidade in pedido_status.items():
    print(f'    {status}: {quantidade} pedidos.')
#aqui se cria uma coluna nova "valore_total" e depois se cria a variavel ranking para 
#criação de tabela de forma decrescente
df['valor_total'] = df['quantidade'] * df['valor_unitario']
ranking = df.groupby('cliente')['valor_total'].sum().sort_values(ascending=False)
print('Maiores clientes:')
# Aqui precisa de for para que no print do resultado não venha colunas indesejadas!###
for cliente, valor_total in ranking.items():
    print(f'    {cliente}, R${valor_total:.2f}')

#encoding para caracteres especiais.
with open ("Resultados.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write('---Relatorio de Vendas---\n')
    arquivo.write('           ---\n')
    arquivo.write(f'Total de pedidos: {todos_pedidos}\n\n')
    arquivo.write(f'Total de clientes: {clientes_unicos}\n\n')
    arquivo.write(f'Status de pedido: \n')
    for status, quantidade in pedido_status.items():
        arquivo.write(f'   {status}: {quantidade} pedidos \n')
    arquivo.write('\n')
    arquivo.write(f'Clientes notáveis: \n')
    for cliente, valor_total in ranking.items():
        arquivo.write(f'  {cliente}: R${valor_total:.2f}\n')
    arquivo.write('\n')
    arquivo.write('       --- FIM ---')


