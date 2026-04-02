def explorar_dados(df):
    print("Primeiras linhas da tabela:")
    print(df.head(), "\n")
    
    print("Informações do dataset:")
    print(df.info(), "\n")
    
    print("Estatísticas das colunas numéricas:")
    print(df.describe(), "\n")
    
    print("Valores nulos por coluna:")
    print(df.isnull().sum(), "\n")

# Função extra: média de vendas por loja
def media_vendas_por_loja(df):
    media_loja = df.groupby('Store')['Weekly_Sales'].mean()
    print("Média de vendas por loja:")
    print(media_loja)

 # Média de vendas nos feriados e não feriados
def vendas_feriado(df):
    resumo = df.groupby('Holiday_Flag')['Weekly_Sales'].mean()
    return resumo

# Correlação entre temperatura, CPI e vendas
def correlacao(df):
    cols = ['Temperature', 'CPI', 'Weekly_Sales']
    corr = df[cols].corr()
    return corr