import matplotlib.pyplot as plt
import pandas as pd

def vendas_por_loja(df):
    vendas_loja = df.groupby('Store')['Weekly_Sales'].sum()
    vendas_loja.plot(kind='bar', figsize=(10,5), color='skyblue')
    plt.title('Total de Vendas por Loja')
    plt.xlabel('Loja')
    plt.ylabel('Vendas Totais')
    plt.tight_layout()
    plt.show()

def vendas_ao_longo_do_tempo(df):
    df_temp = df.copy()
    df_temp['Date'] = pd.to_datetime(df_temp['Date'], dayfirst=True)
    vendas_tempo = df_temp.groupby('Date')['Weekly_Sales'].sum()
    vendas_tempo.plot(figsize=(12,5), color='green')
    plt.title('Vendas Semanais ao Longo do Tempo')
    plt.xlabel('Data')
    plt.ylabel('Vendas Semanais')
    plt.tight_layout()
    plt.show()

def distribuicao_vendas(df):
    df['Weekly_Sales'].plot(kind='hist', bins=30, figsize=(10,5), color='orange')
    plt.title('Distribuição de Vendas Semanais')
    plt.xlabel('Vendas Semanais')
    plt.ylabel('Frequência')
    plt.tight_layout()
    plt.show()

def grafico_feriado(resumo):
    resumo.plot(kind='bar', color=['skyblue', 'orange'])
    plt.title('Média de Vendas: Feriado vs Não Feriado')
    plt.xlabel('Holiday_Flag (0=Não, 1=Sim)')
    plt.ylabel('Weekly Sales')
    plt.show()

def grafico_correlacao(df):
    plt.scatter(df['Temperature'], df['Weekly_Sales'], color='red', label='Temp x Vendas')
    plt.scatter(df['CPI'], df['Weekly_Sales'], color='green', label='CPI x Vendas')
    plt.xlabel('Valor')
    plt.ylabel('Weekly Sales')
    plt.title('Correlação entre Temperatura, CPI e Vendas')
    plt.legend()
    plt.show()