import pandas as pd
dados = pd.read_csv("static/data/dados_tratados.csv")

organizacao = [
    "Questão 1. Sei iniciar os procedimentos administrativos",
    "Questão 1. Sei acompanhar os procedimentos administrativos",
    "Questão 1. Sei obter informações para realizar os procedimentos administrativos",
    "Questão 1.As informações são de simples localização",
    "Questão 1. As informações são de simples compreensão",
    "Questão 1. O pedido de esclarecimentos sobre os procedimentos administrativos é respondido de forma satisfatória (clara e rápida).",
    "Questão 2. Você tem conhecimento sobre como é a jornada de trabalho dos Docentes e/ou dos Técnicos Administrativos em Educação?",
    "Questão 3. Os horários de funcionamento dos setores são amplamente divulgados e de fácil acesso.",
    "Questão 3. O horário de atendimento dos docentes é amplamente divulgado e de fácil acesso.",
    "Questão 3. O horário de atendimento dos técnicos administrativos é amplamente divulgado e de fácil acesso",
    "Questão 3. Considero que a flexibilização de 30 horas é benéfica ao desenvolvimento de atividades na instituição.",
    "Questão 3. Considero que a normativa docente é benéfica ao desenvolvimento de atividades na instituição",
    "Questão 4. Você conhece o organograma administrativo do IFSULDEMINAS da sua unidade?",
    "Questão 5.Conheço as instâncias consultivas",
    "Questão 5. Conheço as instâncias deliberativas?",
    "Questão 6.  Você já participou de alguma consulta ou eleição? "
]

infraestrutura = [
    "Questão 8. Como você avalia a facilidade de acesso",
    "Questão 8. Como você avalia a segurança no Campus",
    "Questão 9.  Como você avalia os serviços de segurança no campus?",
    "Questão 10. Como você avalia o serviço prestado pela biblioteca",
    "Questão 10. Como você avalia a quantidade de livros básicos e periódicos recomendados nas unidades curriculares",
    "Questão 10. Como você avalia a biblioteca quanto ao acesso a computadores, internet e bases de dados disponíveis",
    "Questão 11.  Como você avalia o ambiente para as aulas quanto à adequação ao número de estudantes",
    "Questão 11.  Como você avalia o ambiente para as aulas quanto à acústica",
    "Questão 11.  Como você avalia o ambiente para as aulas quanto à luminosidade",
    "Questão 11.  Como você avalia o ambiente para as aulas quanto à ventilação",
    "Questão 12.  Como você avalia a manutenção/conservação das instalações físicas do seu campus?",
    "Questão 13. Como você avalia o número de equipamentos nos laboratórios de informática?",
    "Questão 14. Como você avalia o número de recursos multimídias?",
    "Questão 15. Como você avalia a adequação dos laboratórios de ensino em relação ao número de alunos?",
    "16. Como você avalia a quantidade de material disponibilizado para as atividades de laboratório ?",
    "Questão 17. As instalações da cantina são adequadas?",
    "Questão 17. Os serviços prestados na cantina são adequados?",
    "Questão17. A diversidade de produtos na cantina",
    "Questão17. A qualidade dos produtos na cantina",
    "Questão 17. As instalações sanitárias e higiene da cantina",
    "Questão18. Como você avalia o espaço físico do campus em relação às necessidades da comunidade acadêmica?",
    "Questão 19. Como você avalia as instalações do campus em relação ao atendimento das pessoas com necessidades específicas?",
    "Questão 20. Como você avalia os serviços de limpeza no campus?"
]

planejamento = [
    "Questão 21. Você já participou de outras avaliações da CPA?",
    "Questão 22. Você já acessou os resultados de outras avaliações da CPA?",
    "Questão 23. Como você considera a divulgação dos resultados deste processo avaliativo?",
    "Questão 24. Há interesse em conhecer o resultado deste processo avaliativo?",
    "Questão 25. Você consegue perceber que os resultados da autoavaliação institucional são utilizados na revisão do planejamento e das ações do IFSULDEMINAS?",
    "Questão 25. Você consegue perceber que foram atendidos os pedidos e sugestões feitos nos questionários das semanas de autoavaliações anteriores?"
]

politicas_estudantis = [
   "Questão 26. Como você avalia o programa de assistência à saúde.",
    "Questão 26. Como você avalia o programa de apoio às pessoas com necessidades educacionais específicas",
    "Questão 26. Como você avalia o programa de auxílio estudantil.",
    "Questão 26. Como você avalia o programa de auxílio à participação em eventos acadêmicos, científicos e tecnológicos.",
    "Questão 26. Como você avalia o programa de mobilidade estudantil nacional e internacional.",
    "Questão 26. Como você avalia o programa de acompanhamento psicológico.",
    "Questão 26. Como você avalia o programa de acompanhamento pedagógico.",
    "Questão 26. Como você avalia o programa de acompanhamento de serviço social",
    "Questão 26. Como você avalia o programa de incentivo ao esporte, ao lazer e a cultura",
    "Questão 26. Como você avalia a organização de grêmios estudantis, centros acadêmicos e diretórios acadêmicos",
    "Questão 26. Como você avalia a divulgação dos programas de atendimento aos discentes"
]

sustentabilidade_financeira = [
    "Questão 27. Como você avalia a compatibilidade entre cursos oferecidos e os recursos disponíveis para cada curso?",
    "Questão 28. Você considera que os recursos financeiros destinados ao IFSULDEMINAS para o desenvolvimento de suas atividades são  suficientes e completos?",
    "Questão 29. Como você avalia a eficiência e eficácia com que os recursos financeiros do IFSULDEMINAS são aplicados?"      
]

dados["Media_Organizacao"] = dados[organizacao].mean(axis=1)
dados["Media_Infraestrutura"] = dados[infraestrutura].mean(axis=1)
dados["Media_Planejamento"] = dados[planejamento].mean(axis=1)
dados["Media_Politicas"] = dados[politicas_estudantis].mean(axis=1)
dados["Media_Financeira"] = dados[sustentabilidade_financeira].mean(axis=1)

dados_ml = dados[
[
"Perfil",
"Unidade",
"Curso",
"Serie",
"Media_Organizacao",
"Media_Infraestrutura",
"Media_Planejamento",
"Media_Politicas",
"Media_Financeira"
]
].copy()

dimensoes = [
"Media_Organizacao",
"Media_Infraestrutura",
"Media_Planejamento",
"Media_Politicas",
"Media_Financeira"
]

# Preencher valores ausentes pela média da dimensão
for coluna in dimensoes:
    dados_ml[coluna] = dados_ml[coluna].fillna(
        dados_ml[coluna].mean()
    )

dados_ml.to_csv(
    "dados_com_perfil.csv",
    index=False
)

   