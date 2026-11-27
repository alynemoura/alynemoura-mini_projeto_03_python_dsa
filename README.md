# Análise Estatística de Dados com NumPy para a Área de Marketing

> **Mini-Projeto 3** do curso **Fundamentos de Linguagem Python — Do Básico a Aplicações de IA**  
> **Data Science Academy**

---

## 📋 Sobre o Projeto

Este projeto aplica **análise estatística descritiva com NumPy** sobre dados fictícios de navegação e compra de uma plataforma de e-commerce. O objetivo é transformar dados brutos em **insights acionáveis** para as áreas de **Marketing** e **Produto (UX)**, apoiando a segmentação de clientes e a otimização de campanhas.

O projeto foi desenvolvido no **VS Code**, com **Python 3.13.5**, e está disponível em dois formatos:

- **`analise_estatistica_de_dados_com_numpay.py`** — script Python com o pipeline completo (geração de dados, análise estatística, visualizações e geração de SQL);
- **`DSA-Python-MiniProjeto3.ipynb`** — notebook Jupyter com a análise organizada em células e narrativa passo a passo.

---

## 🎯 Problema de Negócio

A empresa coleta dados de interação dos usuários (visitas, tempo de sessão, itens no carrinho e valor de compra), mas as decisões de marketing e UX são tomadas com base em intuição e métricas superficiais. Isso gera:

- **Marketing genérico** — campanhas de "tamanho único", com baixo engajamento e desperdício de orçamento;
- **Perda de oportunidades** — dificuldade em identificar e engajar clientes de alto potencial;
- **Decisões não embasadas** — ausência de base quantitativa sobre quais comportamentos se correlacionam com vendas.

### Objetivo Principal

Utilizar análise estatística para **segmentar clientes**, identificar os principais indicadores comportamentais de conversão e fornecer insights para aumentar o **ticket médio** e a **taxa de conversão** da plataforma.

---

## ❓ Perguntas-Chave de Negócio

1. Qual é o perfil médio do usuário em termos de visitas, tempo de navegação e valor de compra (ticket médio)?
2. Quais são as características e comportamentos distintos dos clientes de "Alto Valor"? Eles visitam mais o site? Passam mais tempo navegando?
3. Qual é o comportamento dos usuários que visitam o site, mas não realizam compra? Onde está a oportunidade de conversão?
4. Existe correlação estatisticamente relevante entre tempo no site, itens no carrinho e valor final da compra?

---

## 🛠️ Tecnologias e Bibliotecas

| Ferramenta | Versão | Uso |
|---|---|---|
| **Python** | 3.13.5 | Linguagem base |
| **NumPy** | 2.3.2 | Geração de dados, estatística descritiva e manipulação de arrays |
| **Pandas** | 2.2.3 | Apoio na manipulação de dados e exibição da matriz de correlação |
| **Matplotlib** | 3.10.0 | Visualização gráfica (histograma) |
| **Seaborn** | 0.13.2 | Visualização estatística (heatmap de correlação) |
| **Watermark** | — | Registro de versões do ambiente |
| **VS Code** | — | IDE de desenvolvimento |

---

## 📁 Estrutura do Projeto

O notebook está organizado em:

1. **Definição do Problema de Negócio** — contexto, problema, objetivo, perguntas-chave e impacto esperado;
2. **Importação das Bibliotecas** — setup do ambiente, instalação do NumPy 2.3.2 e reprodutibilidade (`np.random.seed(42)`);
3. **Função para Geração de Dados Fictícios** — 500 usuários com 4 métricas (visitas, tempo no site, itens no carrinho, valor de compra);
4. **Análise Estatística Descritiva** — média, mediana, desvio padrão, máximos/mínimos, gráficos e respostas às perguntas de negócio.

O script `.py` complementa o notebook com a **geração de um arquivo SQL** (`inserir_5000.sql`) contendo os registros simulados, útil para integração com um banco MySQL (`ecommerce_db`).

---

## 🔬 Metodologia

### Geração dos Dados

Foram simulados **500 usuários** (o notebook define `num_usuarios = 500`), com as seguintes métricas:

- **Visitas:** distribuição uniforme entre 1 e 50 (`np.random.randint(1, 51, ...)`);
- **Tempo no site:** distribuição normal (média 20 min, desvio padrão 5), com bônus de `visitas * 0.5` minutos;
- **Itens no carrinho:** base aleatória entre 0 e 7, somada a `visitas // 10` e a `tempo_no_site // 15`, garantindo dependência das visitas e do tempo de navegação;
- **Valor da compra:** `itens_no_carrinho * 35` (preço médio de R$ 35/item) com ruído normal (média 0, desvio padrão 10). Valores são zerados quando não há itens no carrinho e corrigidos para não haver valores negativos.

> A semente aleatória `42` garante **reprodutibilidade** dos resultados.

### Análise Estatística

Foram calculadas, para cada variável:

- **Média** (`np.mean`) — valor central/típico do conjunto;
- **Mediana** (`np.median`) — valor central, menos sensível a outliers;
- **Desvio padrão** (`np.std`) — dispersão dos dados em torno da média;
- **Máximos e mínimos** (`np.max` / `np.min`) — incluindo mínimo apenas entre quem comprou (`valor_col[valor_col > 0]`).

Também foram construídos:

- **Histograma** dos valores de compra com linhas de média, mediana e intervalo de ±1 desvio padrão;
- **Mapa de calor (heatmap)** da matriz de correlação (`np.corrcoef` com `rowvar=False`), exibido via Seaborn.

---

## 📊 Resultados Alcançados

### Perfil Médio do Usuário (Pergunta 1)

| Métrica | Valor |
|---|---|
| Média de Visitas | **25,86** |
| Média de Tempo no Site | **32,78 min** |
| Média de Itens no Carrinho | **7,20** |
| **Ticket Médio** | **R$ 252,70** |
| Mediana do Valor de Compra | R$ 248,13 |
| Desvio Padrão do Valor de Compra | R$ 106,94 |
| Maior Valor de Compra | R$ 530,37 |
| Menor Valor de Compra (entre compradores) | R$ 23,42 |

### Principais Insights

- A **mediana (R$ 248,13)** próxima da **média (R$ 252,70)** indica distribuição relativamente simétrica, sem forte assimetria causada por outliers extremos.
- O **desvio padrão de R$ 106,94** revela alta dispersão no ticket — há espaço para **segmentação por valor**.
- A **correlação entre tempo no site, itens no carrinho e valor de compra** foi confirmada pela construção dos dados e evidenciada na matriz de correlação, validando a hipótese de que **engajamento impulsiona conversão**.
- O histograma com linhas de média, mediana e intervalo de ±1 desvio padrão facilita a identificação de **assimetrias e possíveis outliers**.

### Segmentos Identificados

Com base na análise, é possível derivar pelo menos dois segmentos acionáveis:

1. **Clientes de Alto Valor** — compras acima de R$ 250, com maior número de visitas e maior tempo de navegação;
2. **Visitantes Engajados sem Compra** — navegam, mas não finalizam a compra (oportunidade de conversão via remarketing e melhorias de UX).

---

## 💼 Impacto Esperado no Negócio

- **Segmentação aprimorada** para campanhas personalizadas;
- **Otimização do orçamento de marketing**, priorizando comportamentos correlacionados a compras de alto valor (maior ROI);
- **Subsídio para testes A/B e melhorias de UX** em áreas frequentadas por usuários que não convertem.

---

## ▶️ Como Executar

### Pré-requisitos

- **Python 3.13.5** (versão utilizada no desenvolvimento)
- **VS Code** com a extensão Jupyter (ou Jupyter Notebook instalado)
- MySQL (opcional, apenas se for executar o script SQL gerado)

### Passos

**1. Clone o repositório:**

```bash
git clone https://github.com/seu-usuario/mini_projeto_03_python_dsa.git
cd mini_projeto_03_python_dsa