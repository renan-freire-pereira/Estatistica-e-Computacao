# 📊 Análise Descritiva de Desempenho no Enade 2025

Este projeto tem como objetivo realizar uma análise exploratória e descritiva das notas do **Enade 2025** a partir dos microdados oficiais do **Inep**, utilizando exclusivamente medidas de **posição** e **dispersão**.

---

## 🎯 Objetivo Geral

Analisar e comparar o desempenho geral dos estudantes (`NT_GER`) na edição de 2025 do Enade considerando três recortes institucionais e de ingresso:

* **Universidades Públicas**
* **Universidades Privadas** 

O foco está em identificar as medidas de tendência central e avaliar o grau de variabilidade das notas em cada grupo.

---

## ❓ Perguntas de Pesquisa

### 1. Recorte Geral
* **Tendência Central (Geral):** Entre estudantes de Universidades Públicas e Universidades Privadas, quem apresentou a maior **média** e a maior **mediana** na Nota Geral (`NT_GER`)? Há uma diferença expressiva entre a média e a mediana dentro de cada uma dessas populações?

* **Comparação por Área/Curso (`CO_GRUPO`):** Em quais cursos a média das instituições públicas é superior à das instituições privadas, e com qual **frequência relativa (%)** isso ocorre considerando o total de cursos avaliados?

* **Dispersão:** Qual dos dois recortes (estudantes de pública vs particular) apresenta maior **variabilidade** nos resultados (avaliada pelo **desvio padrão**, **amplitude** e **coeficiente de variação**)? Quem possui um desempenho mais homogêneo?


## 📐 Metodologia e Métricas

Para responder às perguntas propostas, serão calculados os seguintes indicadores para cada recorte:

| Métrica | Descrição e Interpretação |
| :--- | :--- |
| **Média** | Desempenho médio aritmético do grupo (sensível a notas extremas). |
| **Mediana ($Q_2$)** | Nota central do grupo (separa os 50% maiores dos 50% menores). |
| **Média − Mediana** | Se positiva, notas altas puxaram a média para cima; se negativa, notas baixas puxaram a média para baixo. |
| **Desvio Padrão ($DP$)** | O quanto, em média, as notas se afastam da média do grupo (em pontos). |
| **Coeficiente de Variação ($CV$)** | Dispersão relativa em porcentagem ($(DP / \text{Média}) \times 100$), ideal para comparar os grupos de forma justa. |

---

## 📂 Fonte dos Dados

Os dados utilizados nesta análise são os **Microdados do Enade**, disponibilizados publicamente pelo Inep no portal [Gov.br](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/enade).

### Principais variáveis consideradas
* `NT_GER`: Nota geral da prova (composta por 25% de `NT_FG` e 75% de `NT_CE`).
* `CO_CURSO`: Código identificador do curso.
* Categoria administrativa da instituição e indicadores de ingresso por políticas de inclusão social/bolsa (`QE11` / `QE13`).

---

## 📊 Resultados

## 📝 Análise Descritiva

* **Tendência Central:** No resumo geral dos dados, a média das universidades públicas foi de **67,63** pontos (mediana de **69,50**), enquanto nas universidades privadas a média foi de **58,00** pontos (mediana de **58,10**). As instituições públicas apresentaram os maiores valores centrais, com uma diferença de **9,63 pontos** na média e **11,40 pontos** na mediana.
* **Média vs. Mediana (Assimetria):** Dentro de cada grupo, não houve uma distância extrema entre a média e a mediana — nas públicas a diferença foi de **−1,87** ponto (notas mais baixas puxaram levemente a média para baixo) e nas privadas foi de apenas **−0,10** ponto (distribuição bem próxima da simetria).
* **Consistência por Grupo:** As universidades públicas obtiveram média superior em **100% dos grupos avaliados (17 de 17)**, evidenciando um desempenho superior consistente entre as áreas analisadas.
* **Dispersão:** A amplitude foi semelhante entre os dois grupos (**98,20** pontos nas públicas contra **97,60** nas privadas). Porém, pelo **Coeficiente de Variação (CV)** — **22,75%** nas públicas contra **27,77%** nas privadas —, observa-se que as notas nas universidades públicas são **proporcionalmente menos dispersas**, ou seja, mais concentradas em torno da própria média.
* **Efeito de valores extremos:** Em ambos os recortes, a média ficou abaixo da mediana — com destaque para as **Públicas** (`-1.87`), indicando que algumas notas muito baixas puxaram a média para baixo em relação ao centro dos dados.

### 1. Resumo Geral (`NT_GER`)

| Métrica | Pública | Privada |
| :--- | :---: | :---: |
| **Média** | `67.63` | `58.00` |
| **Mediana** | `69.50` | `58.10` |
| **Média − Mediana** | `-1.87` | `-0.10` |
| **Variância** | `236.69` | `259.38` |
| **Desvio Padrão (DP)** | `15.38` | `16.11` |
| **Coeficiente de Variação (CV)** | `22.75%` | `27.77%` |
| **Amplitude** | `98.20` | `97.60` |

---

### 2. Resultados por Grupo / Área (`CO_GRUPO`)

Em **100.00% dos grupos (17/17)**, a média das instituições públicas foi superior à das privadas.

| Código | Grupo / Área | Média Pública | Mediana Pública | Média Privada | Mediana Privada |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `1` | Administração | `63.19` | `64.50` | `52.38` | `52.00` |
| `2` | Direito | `72.66` | `74.80` | `60.52` | `61.70` |
| `13` | Ciências Econômicas | `64.34` | `65.25` | `56.95` | `57.20` |
| `18` | Psicologia | `85.04` | `87.10` | `73.01` | `75.30` |
| `22` | Ciências Contábeis | `53.74` | `54.40` | `44.11` | `43.90` |
| `26` | Design | `84.06` | `86.00` | `75.71` | `77.90` |
| `81` | Relações Internacionais | `70.25` | `72.00` | `59.93` | `60.40` |
| `84` | Tecnologia em Marketing | `70.47` | `72.95` | `62.11` | `63.50` |
| `85` | Tecnologia em Processos Gerenciais | `65.22` | `67.30` | `56.92` | `57.50` |
| `86` | Tecnologia em Gestão de Recursos Humanos | `65.59` | `66.60` | `56.29` | `56.70` |
| `87` | Tecnologia em Gestão Financeira | `52.76` | `49.80` | `49.13` | `48.00` |
| `93` | Tecnologia em Gestão Comercial | `66.46` | `69.10` | `65.39` | `67.10` |
| `94` | Tecnologia em Logística | `62.07` | `63.10` | `53.34` | `53.50` |
| `104` | Tecnologia em Design Gráfico | `77.58` | `80.30` | `67.00` | `68.50` |
| `106` | Tecnologia em Gestão Pública | `54.91` | `55.10` | `54.53` | `54.00` |
| `803` | Jornalismo | `75.52` | `78.00` | `66.35` | `68.10` |
| `804` | Publicidade e Propaganda | `73.63` | `75.30` | `61.98` | `63.50` |
