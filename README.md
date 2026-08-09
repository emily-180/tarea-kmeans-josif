# K-Means — Autoavaliação Institucional

Projeto desenvolvido na disciplina de **Machine Learning**, durante intercâmbio acadêmico na Colômbia, utilizando dados da autoavaliação institucional do **IFSULDEMINAS (2024)**.

## 🎯 Objetivo

Aplicar o algoritmo **K-Means** para identificar padrões de percepção entre os participantes da avaliação, considerando cinco dimensões institucionais:

* Organização institucional
* Infraestrutura
* Planejamento
* Políticas estudantis
* Sustentabilidade financeira

## 🔎 Metodologia

As respostas foram convertidas para uma escala numérica de 1 a 5 e agrupadas por dimensão.

Foram testados valores de `k` entre 2 e 10, utilizando o **coeficiente de Silhueta** para avaliar os agrupamentos.

O melhor resultado foi obtido com **k = 2**, apresentando coeficiente de Silhueta de **0,2873**.

![Visualização da silhueta](static/img/grafico_silhouette.png).

Observação: a inércia ElBow também foi utilizada como critério auxiliar na análise dos agrupamentos. Entretanto, para fins de apresentação no artigo, foi considerado o coeficiente de Silhueta na definição do número de clusters.

## 📊 Resultado

Os dois clusters identificados apresentaram diferentes níveis de avaliação das dimensões institucionais, permitindo observar padrões de percepção entre os diferentes perfis da comunidade acadêmica.

### Visualização dos clusters

![Visualização dos clusters obtidos pelo K-Means](static/img/Resultado.png)

*Figura 1 — Visualização dos agrupamentos obtidos pelo algoritmo K-Means.*

## ▶️ Execução

Clone o repositório:

```bash
git clone https://github.com/emily-180/tarea-kmeans-josif.git
cd tarea-kmeans-josif
```

Crie e ative o ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o notebook:

```bash
jupyter notebook
```

## 🎓 Contexto

Projeto acadêmico desenvolvido durante a disciplina de **Machine Learning** e utilizado como base para trabalho apresentado na **Jornada Científica do IFSULDEMINAS (JOSIF)**.

## 👩‍💻 Autora

**Emily Ferreira**
Graduanda em Sistemas de Informação — IFSULDEMINAS
