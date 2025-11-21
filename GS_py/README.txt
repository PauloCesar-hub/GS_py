===========================================================
TRABALHO DE ANÁLISE ESTATÍSTICA DO MERCADO DE TRABALHO GLOBAL
===========================================================

AUTORES:
- Paulo Cesar de Govea Junior (RM:566034)
- Guilherme Vilela Perez (RM:564422)
- Gustavo Panham Dourado (RM:563904)

DISCIPLINA: Lógica de Programação / Fundamentos de Dados em Python
INSTITUIÇÃO: FIAP – Faculdade de Informática e Administração Paulista
ANO/SEMESTRE: 2025 / 2º Semestre

-----------------------------------------------------------
1. INTRODUÇÃO
-----------------------------------------------------------
O mercado de trabalho global está passando por uma transformação radical,
impulsionada por tecnologias emergentes como inteligência artificial,
automação e robótica. De acordo com a ONU e a OIT, até 2030 milhões de
empregos poderão ser extintos, enquanto novas ocupações surgirão exigindo
requalificação contínua e novas habilidades humanas, como empatia,
criatividade e pensamento crítico.

Este trabalho busca explorar estatisticamente alguns fatores que influenciam
essa evolução mundial do trabalho. A análise é feita com base em dados reais
de países de diferentes continentes, permitindo observar padrões e relações
entre indicadores econômicos e sociais, como PIB per capita, população,
força de trabalho e idade de aposentadoria.

-----------------------------------------------------------
2. OBJETIVOS
-----------------------------------------------------------
O objetivo principal do projeto é desenvolver, em Python, um sistema capaz de:
- Importar dados reais de diferentes países a partir de arquivos CSV;
- Organizar e representar esses dados de maneira estruturada;
- Aplicar funções estatísticas básicas e comparativas sobre os indicadores;
- Permitir a visualização e interpretação dos resultados de forma simples;
- Demonstrar como dados quantitativos podem ajudar a compreender a
  evolução do mercado de trabalho.

-----------------------------------------------------------
3. FONTES DOS DADOS
-----------------------------------------------------------
Os dados utilizados foram obtidos em fontes públicas e confiáveis:

- População: 
  https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population

- PIB per capita (GDP):
  https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)_per_capita

- Idade de aposentadoria:
  https://en.wikipedia.org/wiki/Retirement_age

- Força de trabalho:
  https://en.wikipedia.org/wiki/List_of_countries_by_labour_force

- Setor agrícola (% da força de trabalho):
  https://en.wikipedia.org/wiki/List_of_countries_by_sector_composition_of_the_labor_force

- Dados adicionais de referência: https://www.gapminder.org/data/

-----------------------------------------------------------
4. ESTRUTURA DO PROJETO
-----------------------------------------------------------
O projeto está organizado da seguinte forma:

trabalho_estatistica/
│
├── main.py                → Programa principal, executável
├── dados.py               → Módulo responsável por carregar os arquivos CSV
├── README.txt             → Documento explicativo (este arquivo)
└── dados/
    ├── populacao.csv
    ├── pib_per_capita.csv
    ├── idade_aposentadoria.csv
    ├── forca_trabalho.csv
    └── agricultura.csv

Cada CSV contém dados de 20 países e 1 variável, totalizando 5 variáveis.

-----------------------------------------------------------
5. COMO EXECUTAR O PROGRAMA
-----------------------------------------------------------
1. Extraia a pasta “trabalho_estatistica” em um diretório de sua escolha.
2. Certifique-se de que os arquivos CSV estejam na pasta “dados”.
3. Abra o terminal ou prompt de comando no diretório do projeto.
4. Execute o comando:
   > python main.py
5. O programa exibirá:
   - Os dados de um indicador (ex: PIB per capita)
   - Todos os dados de um país específico (ex: Brasil)
   - Cálculo da média, variância, média ponderada e correlação

-----------------------------------------------------------
6. FUNCIONALIDADES DISPONÍVEIS
-----------------------------------------------------------

FUNÇÕES DE EXIBIÇÃO:
- apresenta_dado(nome_dado)
  → Exibe o valor de uma variável (como PIB ou população) para todos os países.

- apresenta_pais(nome_pais)
  → Exibe todos os indicadores disponíveis para um país específico.

FUNÇÕES ESTATÍSTICAS:
- calcula_media(nome_dado)
  → Retorna a média simples dos valores do indicador.

- calcula_variancia(nome_dado)
  → Calcula a variância, mostrando o quanto os valores se afastam da média.

- calcula_media_ponderada(nome_dado, peso)
  → Calcula a média ponderada de um indicador, levando em conta um peso (ex: população).

- calcula_correlacao(dado1, dado2)
  → Mede a relação entre duas variáveis (ex: PIB per capita x População).
    O resultado varia entre -1 e 1, indicando o grau de correlação.

-----------------------------------------------------------
7. METODOLOGIA E INTERPRETAÇÃO
-----------------------------------------------------------
O programa utiliza estruturas de dicionários em Python para consolidar dados
provenientes de diferentes fontes CSV. Cada país é representado como uma
entrada de dicionário com suas respectivas variáveis.

As funções estatísticas permitem analisar:
- Dispersão (variância): mostra desigualdade ou equilíbrio entre os países.
- Média ponderada: evidencia o impacto de países com maior peso econômico ou populacional.
- Correlação: indica dependência entre fatores, como se países mais ricos tendem
  a ter menor percentual da população em agricultura, por exemplo.

-----------------------------------------------------------
8. RESULTADOS E DISCUSSÃO
-----------------------------------------------------------
Com base nos dados, observam-se tendências globais como:
- Países com maior PIB per capita tendem a ter menor dependência da agricultura.
- Populações maiores nem sempre significam PIB mais alto.
- A idade média de aposentadoria varia pouco entre países desenvolvidos, mas
  pode ser menor em países emergentes.

Essas relações refletem como o desenvolvimento econômico e o avanço tecnológico
impactam o perfil do trabalho e a estrutura produtiva mundial.

-----------------------------------------------------------
9. CONCLUSÕES
-----------------------------------------------------------
O trabalho evidencia que a análise de dados é uma ferramenta poderosa para
compreender as dinâmicas globais do emprego e da economia.  
Com poucos recursos de programação e bibliotecas nativas do Python, é possível
construir sistemas robustos de análise estatística e extrair conclusões relevantes
sobre fenômenos complexos.

Além disso, o exercício reforça a importância de dados abertos e padronizados
para embasar políticas públicas e decisões empresariais de forma ética e sustentável.

-----------------------------------------------------------
10. POSSÍVEIS EXTENSÕES
-----------------------------------------------------------
- Adicionar gráficos de correlação e distribuição (usando Matplotlib).
- Integrar uma API de dados em tempo real (como a do Banco Mundial).
- Criar uma interface gráfica simples com Tkinter ou Streamlit.
- Expandir para mais variáveis (educação, IDH, desigualdade GINI etc).

-----------------------------------------------------------
11. REFERÊNCIAS
-----------------------------------------------------------
- Organização Internacional do Trabalho (OIT)
- Organização das Nações Unidas (ONU)
- Wikipedia – Listas de países (2024)
- Gapminder Data Portal (https://www.gapminder.org)
- Brasil Escola – Conceitos de variância e média
- IBGE – Indicadores econômicos e demográficos
