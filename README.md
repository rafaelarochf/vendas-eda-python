# Projeto de Análise de Vendas em PY

Este projeto consiste em uma Análise Exploratória de Dados (EDA) aplicada ao setor de varejo. O objetivo principal é extrair insights valiosos sobre o comportamento das vendas semanais em diferentes unidades, utilizando Python para processamento e visualização de dados. Desenvolvido como parte do meu portfólio, este trabalho demonstra a aplicação prática de bibliotecas de análise para resolver problemas reais de monitoramento de performance.

---

## Estrutura do Projeto

```
04-projeto-python/
├── dados/             # Base de dados CSV (arquivos brutos e processados)
├── scripts/           # Scripts Python para execução do pipeline
│   ├── main.py        # Arquivo principal para rodar o projeto
│   ├── analise.py     # Funções de limpeza e tratamento de dados
│   └── graficos.py    # Funções para geração de visualizações
├── imagens/           # Gráficos e plots gerados (PNG, JPG, etc.)
├── README.md          # Documentação do projeto
└── requirements.txt   # Bibliotecas necessárias (Pandas, Matplotlib, etc.)
```

---

## Objetivos do Projeto

1. Explorar os dados de vendas:
   - Primeiras linhas da tabela
   - Informações gerais do dataset
   - Estatísticas das colunas numéricas
   - Verificação de valores nulos

2. Visualizar informações relevantes com gráficos:
   - Total de vendas por loja
   - Evolução das vendas semanais ao longo do tempo
   - Distribuição das vendas semanais
   - Comparação entre vendas em feriados e não feriados
   - Correlação entre temperatura, CPI e vendas

3. Preparar análises futuras:
   - Investigar padrões de vendas em feriados
   - Explorar correlação entre variáveis externas e vendas


## Conclusão

Com base na análise, identifiquei que as lojas com maior volume de vendas apresentaram picos nas semanas de feriado, e a correlação entre temperatura e vendas sugeriu que fatores externos impactam o consumo. Isso aponta para a necessidade de ajustar estratégias de vendas em datas especiais e monitorar variáveis climáticas para prever a demanda.


---

## Gráficos Gerados e Análises

### 1. Total de Vendas por Loja
![Total de Vendas](imagens/total-vendas.png)
> Este gráfico mostra quais lojas tiveram o maior volume de vendas. É útil para identificar lojas mais lucrativas.

### 2. Vendas Semanais ao Longo do Tempo
![Vendas Semanais](imagens/vendas-semanal.png)
> Visualiza a evolução das vendas semanais ao longo do tempo, permitindo observar tendências, sazonalidade e possíveis picos.

### 3. Distribuição de Vendas Semanais
![Distribuição](imagens/distribuicao.png)
> Mostra como os valores de vendas se distribuem. É possível ver se há muitas vendas concentradas em um intervalo ou se existem valores extremos.

### 4. Média de Vendas: Feriado vs Não Feriado
![Feriado vs Não Feriado](imagens/feriado-noferiado.png)
> Compara a média de vendas em feriados e não feriados, mostrando o impacto de datas especiais no desempenho das lojas.

### 5. Correlação entre Temperatura, CPI e Vendas
![Temperatura e Vendas](imagens/temperatura.png)
> Analisa a relação entre variáveis externas (temperatura e CPI) e as vendas semanais. Pode ajudar a entender fatores que influenciam o comportamento do consumidor.

---

## Como Executar


1. Instalar as dependências do projeto:

```bash
pip install -r requirements.txt
```


2. Executar o script principal

```bash
python scripts/main.py
```


### Os gráficos serão exibidos automaticamente e as análises serão impressas no terminal.

## Tecnologias Utilizadas

- Python
- Pandas
- Matplotlib