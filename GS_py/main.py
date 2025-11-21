# ===============================================
# Trabalho: Análise Estatística do Mercado de Trabalho Global
# Autores:
# - Paulo Cesar de Govea Junior (RM:566034)
# - Guilherme Vilela Perez (RM:564422)
# - Gustavo Panham Dourado (RM:563904)
# ===============================================

from dados import carregar_dados
import math

# Carregar dados dos CSVs
dados = carregar_dados()

# -----------------------------------------------
# Funções de exibição
# -----------------------------------------------

def apresenta_dado(nome_dado):
    """Mostra os valores de um dado (ex: 'PIB per capita', 'População') para todos os países"""
    print(f"\n--- {nome_dado.upper()} ---")
    for pais, info in dados.items():
        valor = info.get(nome_dado, "N/A")
        print(f"{pais}: {valor}")


def apresenta_pais(nome_pais):
    """Mostra todos os dados disponíveis para um país"""
    pais = nome_pais.strip().title()
    if pais in dados:
        print(f"\n--- Dados de {pais} ---")
        for chave, valor in dados[pais].items():
            print(f"{chave}: {valor}")
    else:
        print(f"{pais} não encontrado na base de dados.")


# -----------------------------------------------
# Funções estatísticas
# -----------------------------------------------

def calcula_media(nome_dado):
    valores = [v[nome_dado] for v in dados.values() if isinstance(v.get(nome_dado), (int, float))]
    return sum(valores) / len(valores)


def calcula_variancia(nome_dado):
    media = calcula_media(nome_dado)
    valores = [v[nome_dado] for v in dados.values() if isinstance(v.get(nome_dado), (int, float))]
    return sum((x - media) ** 2 for x in valores) / len(valores)


def calcula_media_ponderada(nome_dado, peso):
    numerador = 0
    denominador = 0
    for info in dados.values():
        valor = info.get(nome_dado)
        peso_val = info.get(peso)
        if isinstance(valor, (int, float)) and isinstance(peso_val, (int, float)):
            numerador += valor * peso_val
            denominador += peso_val
    return numerador / denominador if denominador != 0 else None


def calcula_correlacao(dado1, dado2):
    x = [v[dado1] for v in dados.values() if isinstance(v.get(dado1), (int, float)) and isinstance(v.get(dado2), (int, float))]
    y = [v[dado2] for v in dados.values() if isinstance(v.get(dado1), (int, float)) and isinstance(v.get(dado2), (int, float))]

    if len(x) != len(y) or len(x) == 0:
        return None

    media_x = sum(x) / len(x)
    media_y = sum(y) / len(y)

    numerador = sum((x[i] - media_x) * (y[i] - media_y) for i in range(len(x)))
    denominador = math.sqrt(sum((xi - media_x) ** 2 for xi in x) * sum((yi - media_y) ** 2 for yi in y))
    return numerador / denominador if denominador != 0 else 0


# -----------------------------------------------
# Programa principal
# -----------------------------------------------

if __name__ == "__main__":
    apresenta_dado("PIB per capita")
    apresenta_pais("Brazil")

    print("\nMédia PIB per capita:", round(calcula_media("PIB per capita"), 2))
    print("Variância PIB per capita:", round(calcula_variancia("PIB per capita"), 2))
    print("Média ponderada PIB per capita (peso: população):", round(calcula_media_ponderada("PIB per capita", "População"), 2))
    print("Correlação PIB per capita x População:", round(calcula_correlacao("PIB per capita", "População"), 3))
