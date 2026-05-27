import pandas as pd

df = pd.read_csv('data.csv', encoding='latin-1')

print('Formato do dataset:')
print(df.shape)

print('\nPrimeiras linhas:')
print(df.head())

print('\nInformações gerais:')
print(df.info())

print('\nValores ausentes por coluna:')
print(df.isnull().sum())

df_limpo = df.dropna(subset=['CustomerID', 'Description'])
df_limpo = df_limpo[df_limpo['Quantity'] > 0]
df_limpo = df_limpo[df_limpo['UnitPrice'] > 0]

print(f'Antes da limpeza: {df.shape[0]} linhas')
print(f'Depois da limpeza: {df_limpo.shape[0]} linhas')
print(f'Linhas removidas: {df.shape[0] - df_limpo.shape[0]}')

df_limpo = df_limpo.copy()
df_limpo['Receita'] = df_limpo['Quantity'] * df_limpo['UnitPrice']
df_limpo['InvoiceDate'] = pd.to_datetime(df_limpo['InvoiceDate'])
df_limpo['Mes'] = df_limpo['InvoiceDate'].dt.month
df_limpo['Ano'] = df_limpo['InvoiceDate'].dt.year

top_produtos = df_limpo.groupby('Description')['Quantity'].sum()
top_produtos = top_produtos.sort_values(ascending=False).head(10)
print('\nTop 10 produtos mais vendidos:')
print(top_produtos)

receita_mensal = df_limpo.groupby(['Ano', 'Mes'])['Receita'].sum().reset_index()
print('\nReceita mensal:')
print(receita_mensal)

receita_pais = df_limpo.groupby('Country')['Receita'].sum().reset_index()
receita_pais = receita_pais.sort_values('Receita', ascending=False).head(10)
print('\nTop 10 países por receita:')
print(receita_pais)


df_limpo.to_csv('ecommerce_limpo.csv', index=False)
receita_mensal.to_csv('receita_mensal.csv', index=False)
receita_pais.to_csv('receita_pais.csv', index=False)
print('\nArquivos exportados com sucesso!')