import pandas as pd
from analise import explorar_dados, vendas_feriado, correlacao
from graficos import vendas_por_loja, vendas_ao_longo_do_tempo, distribuicao_vendas, grafico_feriado, grafico_correlacao

# 1. Ler CSV
caminho_csv = r"C:\portifolio-analise-dados\04-projeto-python\dados\vendas.csv"
df = pd.read_csv(caminho_csv)

# 2. Explorar dados
explorar_dados(df)

# 3. Gráficos básicos
vendas_por_loja(df)
vendas_ao_longo_do_tempo(df)
distribuicao_vendas(df)

# 4. Próximos passos
# Feriados
resumo_feriado = vendas_feriado(df)
grafico_feriado(resumo_feriado)

# Correlação
grafico_correlacao(df)
