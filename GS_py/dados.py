import csv
import os

def carregar_dados():
    """Carrega todos os arquivos CSV e combina em um único dicionário"""
    base_path = os.path.join(os.path.dirname(__file__), "dados")
    arquivos = {
        "População": "populacao.csv",
        "PIB per capita": "pib_per_capita.csv",
        "Idade de aposentadoria": "idade_aposentadoria.csv",
        "Força de trabalho": "forca_trabalho.csv",
        "% Agricultura": "agricultura.csv"
    }

    dados = {}

    for nome_dado, arquivo in arquivos.items():
        caminho = os.path.join(base_path, arquivo)
        with open(caminho, newline='', encoding='utf-8') as csvfile:
            leitor = csv.DictReader(csvfile)
            for linha in leitor:
                pais = linha["País"].title()
                valor = linha[nome_dado]
                try:
                    valor = float(valor.replace(",", ""))  # Converte para número
                except:
                    valor = valor  # mantém texto se não for número
                if pais not in dados:
                    dados[pais] = {}
                dados[pais][nome_dado] = valor

    return dados
