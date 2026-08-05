import pandas as pd
import numpy as np

dados = pd.read_csv("static/data/Questionario 2024_2.csv")

escala_geral = {
    "discordo plenamente": 1,
    "discordo": 2,
    "não concordo nem discordo": 3,
    "não concordo, nem discordo": 3,
    "concordo": 4,
    "concordo plenamente": 5,

    "não": 1,
    "parcialmente": 3,
    "sim": 5,

    "muito ruim": 1,
    "muito ruins": 1,
    "ruim": 2,
    "ruins": 2,
    "regular": 3,
    "regulares": 3,
    "boa": 4,
    "boas": 4,
    "bom": 4,
    "bons": 4,
    "bom/boa": 4,
    "bons/boas": 4,
    "muito boa": 5,
    "muito boas": 5,
    "muito bom": 5,
    "muito bons": 5,
    "muito bom/boa": 5,
    "muito bons/boas": 5,

    "totalmente ineficiente": 1,
    "ineficiente": 2,
    "nem eficiente e nem ineficiente": 3,
    "eficiente": 4,
    "totalmente eficiente": 5,

    "totalmente imperceptível": 1,
    "imperceptível": 2,
    "não é perceptível nem imperceptível": 3,
    "perceptível": 4,
    "totalmente perceptível": 5,

    # Respostas sem opinião (ignoradas nas análises)
    "não sei": np.nan,
    "não sei dizer": np.nan,
    "não sei responder": np.nan,
    "prefiro não responder": np.nan,
    "não se aplica": np.nan
}

dados = dados.applymap(
    lambda x: escala_geral.get(str(x).strip().lower(), x)
    if isinstance(x, str) else x
)

dados.to_csv(
    "dados_tratados.csv",
    index=False
)