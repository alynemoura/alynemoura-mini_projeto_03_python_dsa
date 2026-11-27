# Instala o pacote watermark
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from watermark import watermark 
import pkg_resources
import os
# Definir uma semente para reprodutibilidade dos resultados
np.random.seed(42)

print(watermark(author="Data Science Academy"))

print("Versões das bibliotecas:")
print(f"NumPy: {np.__version__}")
print(f"Pandas: {pd.__version__}")
print(f"Backend do matplotlib: {plt.get_backend()}")
versao= pkg_resources.get_distribution("matplotlib").version
print(f"Versão do matplotlib: {versao}")
#print(f"matplotlib: {matplotlib.__version__}") 
print(f"seaborn: {sns.__version__}")


# Função para Geração de Dados Fictícios
# Vamos criar um conjunto de dados para 5000 usuários. Cada usuário terá 4 métricas assoxiadas
# visitas: número de vezes que o usuário visitou o site no mês
# Tempo no site: total em minutos que o usuário passou no site.
# itens no carrinho: número de itens que o usuário adicinou no carrinho
# valor da compra: total em R$ da compra realizada pelo usuário no mês

# Definir o número de usuários:
num_usuarios = 5000

# gerar o número de visitas (entre 1 e 50):
visitas = np.random.randint(1, 51, size= num_usuarios)

# gerar o tempo no site
tempo_no_site = np.random.normal(loc= 20, scale= 5,  size= num_usuarios) + (visitas * 0.5)
tempo_no_site = np.round(tempo_no_site, 2) # arredonda para 2 casa decimais

# gerar o número de itens no carrinho
itens_no_carrinho = np.random.randint(0, 8, size = num_usuarios) + (visitas // 10)

# garante que o tempo no site também influencie positivamente
itens_no_carrinho = (itens_no_carrinho + (tempo_no_site // 15)).astype(int)

# gerar o valor da compra (correlacionado com os itens no carrinho)
# Preço médio por item R$ 35, com alguma variação aleatória
valor_compra = (itens_no_carrinho * 35) + np.random.normal(loc= 0, scale= 10, size= num_usuarios)

print(type(valor_compra))
print(type(itens_no_carrinho))

# Se não houver itens no carrinho, o valor de compra deve ser 0
valor_compra[itens_no_carrinho == 0] = 0
valor_compra[valor_compra < 0] = 0 # corrigir valores negativos que possam surgir
valor_compra  =  np.round(valor_compra, 2)

# Unindo tudo em uma unica matriz(ndarray)
# cada linha representa um usuário, cada coluna uma mértica
dados_ecommerce = np.column_stack((visitas, tempo_no_site, itens_no_carrinho, valor_compra))

print("\nShape da nossa massa de dados:", dados_ecommerce.shape)
print("\nExemplo dos 5 primeiros usuários (linhas):")
print("\nColunas: [Visitas, Tempo no Site (min), Itens no Carrinho, Valor da Compra (R$)]\n")
print(dados_ecommerce[:5])


# Usando um script Python para gerar SQL com lotes
def gerar_sql_completo(dados):
    with open("inserir_5000.sql", 'w', encoding='utf-8') as f:
        f.write("USE ecommerce_db;\n\n")
        f.write("-- Inserindo 5000 registros\n")
        f.write("START TRANSACTION;\n\n")
        
        # Processar em lotes
        for i in range(0, len(dados), 500):
            lote = dados[i:i+500]
            f.write(f"-- Lote {i//500 + 1}\n")
            f.write("INSERT INTO usuarios (visitas, tempo_no_site, itens_no_carrinho, valor_compra) VALUES\n")
            
            for j, linha in enumerate(lote):
                visitas, tempo, itens, valor = linha
                linha_sql = f"({int(visitas)}, {float(tempo):.2f}, {int(itens)}, {float(valor):.2f})"
                linha_sql += ",\n" if j < len(lote) - 1 else ";\n\n"
                f.write(linha_sql)
            
            print(f"Lote {i//500 + 1} processado")
        
        f.write("COMMIT;\n\n")
        f.write("SELECT COUNT(*) AS total FROM usuarios;\n")
    
    print("✅ SQL gerado: inserir_5000.sql")

gerar_sql_completo(dados_ecommerce)

print("\n" + "="*50)
print("📌 COMO INSERIR OS 5000 REGISTROS:")
print("="*50)
print("\nOPÇÃO 1 - SQL (mais fácil):")
print("1. Abra o arquivo 'inserir_5000.sql' no MySQL Workbench")
print("2. Execute o script completo (Ctrl+Shift+Enter)")
print("3. Aguarde a execução (cerca de 5-10 segundos)")
print("\nOPÇÃO 2 - CSV (mais rápido):")
print("1. Copie 'dados_5000.csv' para a pasta de uploads do MySQL")
print("2. Execute o script de importação")
print("="*50) 


# Separando as colunas para facilitar a leitura do código 
visitas_col = dados_ecommerce[:, 0]
tempo_col = dados_ecommerce[:, 1]
itens_col = dados_ecommerce[:, 2]
valor_col = dados_ecommerce[:, 3]
print(f"\n\n")
print("---ANÁLISE ESTATÍSTICA GERAL---")

# Média
media_visitas = np.mean(visitas_col)
media_tempo = np.mean(tempo_col)
media_itens = np.mean(itens_col)
media_valor = np.mean(valor_col)

print(f"\nMédia de Visitas: {media_visitas:.2f}")
print(f"\nMédia de Tempo no Site: {media_tempo:.2f}")
print(f"\nMédia de Itens no carrinho: {media_itens:.2f}")
print(f"\nMédia de Valor de Compra (Ticket Médio): {media_visitas:.2f}")

# Mediana (valor  central, menos sensível a outliers)
mediana_valor = np.median(valor_col)
print(f"\nMediana de Valor de Compra: R$ {mediana_valor:.2f}")

# Desvio Padrão (dispersão dos dados)
std_valor = np.std(valor_col)
print(f"\nDesvio Padrão do Valor de Compra: R$ {std_valor:.2f}")

# Valores Max e Min 
max_valor = np.max(valor_col)
min_valor_positivo = np.min(valor_col[valor_col > 0])  # apenas entre quem comprou
print(f"\nMaior Valor de Compra:  R${max_valor:.2f}")
print(f"\nMenor Valor de Compra (de quem comprou):  R${min_valor_positivo:.2f}")


# Pergunrta 1: Qual é o perfil médio do nosso usuário em termos de visitas, tempo de navegação e valor de compra (ticket médio)?

# Criando o Gráfico
#Este gráfico abaixo mostra o histograma dos valores de compra com linhas verticais indicando a média (vermelho),
# a mediana (laranja) e o intervalo de um desvio padrão acima e abaixo da média (linhas verdes).
# Isso facilita a análise de como os dados estão distribuídos e se existem possíveis outliers ou assimetrias.

plt.figure(figsize=(12, 5))
plt.hist(valor_col, bins=30, color= 'skyblue', edgecolor = 'black', alpha = 0.7)
plt.axvline(mediana_valor, color = 'black', linestyle = '--', linewidth = 2, label = f'Mediana = R$ {mediana_valor:.2f}')
plt.axvline(media_valor, color = 'red', linestyle = ':', linewidth = 2, label = f'Média = R$ {media_valor:.2f}')
plt.axvline(media_valor - std_valor, color = 'green', linestyle = ':', linewidth = 2, label = f'-1 DP = R$ {media_valor - std_valor:.2f}')
plt.axvline(media_valor + std_valor, color='green', linestyle=':', linewidth=2, label=f'+1 DP = R$ {media_valor + std_valor:.2f}') 
plt.title('Distribuição dos Valores de Compra')
plt.xlabel('Valor Compra (R$)')
plt.ylabel('Frequência')
plt.legend()
plt.grid(alpha = 0.3)
plt.show()         

# Resposta da pergunta 1: O usuário acessa o site, em média, 26 vezes por mês, permanecendo em média 33 minutos
# adicionando, aproximadamenrte, 7 itens no carrinho e realiza compras com tickt médio de R$ 25.67
# O gasto típico fica próximo da mediana R$ 256,81. Mas há uma grande varição entre cliente, alguns compra valores
# baixos a partir de R$ 18,54 enquanto outros chegam a gastar R$ 539,64


# Pergunrta 2: Quais são as características e comportamentos distintos dos nossos clientes de "Alto valor"?
# Eles visitam mais o site?  Passam mais tempo navegando?

# Filtro Booleanon para clientes com  compras > R$ 250
filtro_alto_valor = dados_ecommerce[:, 3] > 250
clientes_alto_valor = dados_ecommerce[filtro_alto_valor]
print("\n---ANÁLISE: CLIENTES DE ALTO VALOR (Compras > R$ 250) ---\n")
print(f"Número de clientes de alto valor: {clientes_alto_valor.shape[0]}")

# Estatísticas deste segmento
media_visitas_alto_valor = np.mean(clientes_alto_valor[:, 0])
media_tempo_alto_valor = np.mean(clientes_alto_valor[:, 1])

print(f"Média de visitas desses clientes: {media_visitas_alto_valor:.2f}")
print(f"Média de tempo no site desses clientes: {media_tempo_alto_valor:.2f} min")

# Resposta da Pergunta 2: Os clientes de alto valor (aqueles que gastam mais de R$ 250) visitamo site com maior frequência, em 
# média 33 veazes por mês, e permanecem mais tempo navegando, cerca de 37 minutos por sessão. Esse comportamento indica um alto 
# nível de engajamento, sugerindo que quanto mais esses usuários interagem com a plataforma, maior tende a ser o valor
# de suas compras.


# Pergunrta 3: Qual é o comportamento dos usuários que visitam o site, mas não realizam nenhuma compra? Onde está  a 
# oportunidade de conversão coom este grupo?

# Filtro para visitantes que não compraram
visitantes_sem_compras = dados_ecommerce[dados_ecommerce[:, 3] == 0]

print("\n--- ANÁLISE: VISITANTES QUE NÂO COMPRAM ---\n")
print(f"Número de visitantes que não compraram: {visitantes_sem_compras.shape[0]}")

#Estatísticas deste segmento
media_tempo_sem_compra = np.mean(visitantes_sem_compras[:, 1])
media_visitas_sem_compra = np.mean(visitantes_sem_compras[:, 0])

print(f"Média de visitas desses visitantes: {media_tempo_sem_compra:.2f}")
print(f"Apesar de não comprarem, eles passam em média {media_tempo_sem_compra:.2f} min no site.") 

# Resposta da pergunta 3: Os usuários que não realizam compras visitam o site em média 7 vezes e permanecem cerca de 15 minutos
# navegando, mas não finalizam nenhuma transação. Esse comportamento mostra que, mesmo com algum nível de interesse, eles
# acabam desistindo antes da compra, representando uma oportunidade para ações de remarketing, otimização do checkout e 
# estratégias de incentivo, como descontos ou frete grátis, apra aumentar a conversão.



# Pergunta 4:  Existe uma relação estatisticamente entre o tempo gasto no site, o número de itens no carrinho e o 
# valor final da compra?

# A função np.corrcoef calcula a matriz de correlação
# rowvar=False indica que as colunas são as variáveis

matriz_correlacao = np.corrcoef(dados_ecommerce, rowvar= False)

print("\n--- MATRIZ DE CORRELAÇÃO ---\n")
print("[Visitas, Tempo, Itens, Valor]\n")
print(np.round(matriz_correlacao, 2))

# Calcula a matriz de correlação
matriz_correlacao = np.corrcoef(dados_ecommerce, rowvar= False)

# Define os nomes das variáveis
nomes_variaveis = ["Visitas", "Tempo no Site", "Itens no Carrinho", "Valor da Compra"]

# Converte em DataFrame para exibir com rótulos
df_correlacao = pd.DataFrame(matriz_correlacao,
                             index= nomes_variaveis,
                             columns= nomes_variaveis)

# Matriz de correlação (mapa de calor)
plt.figure(figsize =(7, 5))
sns.heatmap(df_correlacao, annot= True, cmap="Blues", fmt=".2f")
plt.title("Matriz de Correlação")
plt.show()