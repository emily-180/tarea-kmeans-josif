import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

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

resultados = []

for k in range(2, 11):
    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = modelo.fit_predict(X)
    inertia = modelo.inertia_
    sil = silhouette_score(X, labels)
    resultados.append((k, inertia, sil))
    print(f"k={k} | Inércia={inertia:.2f} | Silhouette={sil:.4f}")

df_resultados = pd.DataFrame(resultados, columns=["k", "Inercia", "Silhouette"])

melhor_k = df_resultados.loc[df_resultados["Silhouette"].idxmax()]
print(f"\nMelhor k pelo Silhouette Score: k={int(melhor_k['k'])} (silhouette={melhor_k['Silhouette']:.4f})")

# Gráfico do método Elbow
plt.figure(figsize=(8, 5))
plt.plot(df_resultados["k"], df_resultados["Inercia"], marker="o")
plt.xlabel("Número de Clusters (k)")
plt.ylabel("Inércia (WCSS)")
plt.title("Método Elbow")
plt.grid(True)
plt.savefig("grafico_elbow.png", dpi=300, bbox_inches="tight")
plt.close()

# Gráfico do Silhouette Score
plt.figure(figsize=(8, 5))
plt.plot(df_resultados["k"], df_resultados["Silhouette"], marker="o", color="orange")
plt.xlabel("Número de Clusters (k)")
plt.ylabel("Silhouette Score")
plt.title("Comparação do Silhouette Score por k")
plt.grid(True)
plt.savefig("grafico_silhouette.png", dpi=300, bbox_inches="tight")
plt.close()

df_resultados.to_csv("validacao_k_resultados.csv", index=False)

print("\nGráficos e resultados salvos com sucesso!")