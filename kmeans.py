import pandas as pd
from sklearn.cluster import KMeans

dados = pd.read_csv("static/data/dados_com_perfil.csv")

X = dados[
    [
    "Media_Organizacao",
    "Media_Infraestrutura",
    "Media_Planejamento",
    "Media_Politicas",
    "Media_Financeira"
    ]
]

modelo = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

dados["Cluster"] = modelo.fit_predict(X)

print(dados["Cluster"].value_counts())

dados.to_csv(
    "resultado_clusters_completo.csv",
    index=False
)

print("Arquivo criado!")

print("\nQuantidade por cluster:")
print(dados["Cluster"].value_counts())

print("\nMédia das dimensões por cluster:")
print(
    dados.groupby("Cluster")[
        [
            "Media_Organizacao",
            "Media_Infraestrutura",
            "Media_Planejamento",
            "Media_Politicas",
            "Media_Financeira"
        ]
    ].mean()
)

print("\nDistribuição percentual por perfil:")
print(
    pd.crosstab(
        dados["Perfil"],
        dados["Cluster"],
        normalize="index"
    ).round(3) * 100
)

print("\nDistribuição percentual por unidade:")
print(
    pd.crosstab(
        dados["Unidade"],
        dados["Cluster"],
        normalize="index"
    ).round(3) * 100
)