<div align="center">
<p align="center">
  <img src="assets/compbot-header.svg" alt="CompBot UFRRJ - Chatbot acadêmico para estudantes de Ciência da Computação da UFRRJ" width="100%">
</p>

<p align="center">
  <a href="README.md"><img src="assets/btn-pt-br.svg" alt="PT-BR" height="34"></a>
  <a href="README.en.md"><img src="assets/btn-eng.svg" alt="ENG" height="34"></a>
</p>

[![Python](https://img.shields.io/badge/Python-3.13.5-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![pyTelegramBotAPI](https://img.shields.io/badge/pyTelegramBotAPI-4.33-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://github.com/eternnoir/pyTelegramBotAPI)
[![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.27.2.3-CC2936?style=flat-square&logo=artifexsoftware&logoColor=white)](https://pymupdf.readthedocs.io)
[![Status](https://img.shields.io/badge/Status-Em_desenvolvimento-brightgreen?style=flat-square)]()

</div>

## 📌 Sobre
<div align="center">
  <p>
    O <b>CompBot UFRRJ</b> é um chatbot do Telegram criado para apoiar os estudantes de Ciência da Computação da Universidade Federal Rural do Rio de Janeiro (UFRRJ). Ele ajuda a tomar decisões na hora da matrícula, entender as cadeias de pré-requisitos, planejar o semestre e acompanhar o caminho até a formatura.
  </p>
</div>

---

## 🌐 Funcionalidades

- **Navegação por disciplinas** — por matriz curricular (2023 e 2026), por período e também as optativas. Cada disciplina mostra descrição, professor, carga horária, oferta, pré-requisitos, o que ela tranca e uma playlist recomendada
- **Calendário Acadêmico** — datas importantes da matrícula, contagem de dias para o fim do semestre e o PDF do calendário
- **Atividades Extensionistas** — componentes de extensão do curso (código, carga horária e modalidade) e exemplos de projetos extensionistas
- **FAQ** — perguntas frequentes sobre matrícula, disciplinas, documentos e extensão
- **Links úteis** — site do curso e Quiz Vocacional
- **Análise via histórico** — envie o PDF do histórico do SIGAA e o bot compara seu desempenho nas disciplinas iniciais com o de outros alunos usando K-Means
- **Interface por botões, em português** — sem precisar navegar por portais acadêmicos complicados :)
- **Conteúdo em JSON** — disciplinas, matrizes, extensão e FAQ ficam em `data/`, então dá pra atualizar o conteúdo sem mexer em código Python

---

## 🛠️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Backend | Python |
| Frontend | Telegram (pyTelegramBotAPI) |
| Leitura de PDF | pdfplumber, PyMuPDF |
| Análise de dados | pandas, scikit-learn (K-Means) |
| Dados | Currículo e catálogo de disciplinas oficiais da UFRRJ, em JSON |

---

## Fluxo de Navegação

```mermaid

%%{init: {'theme': 'dark'}}%%
flowchart TB
 subgraph LEGENDA["Legenda"]
        L_BTN["Botão"]
        L_TXT["Texto exibido na tela"]
        L_NEU["Elemento neutro"]
  end

    WELCOME["Bem-vindo ao CompBot UFRRJ!<br/>Escolha uma opção:"] --> BTN_AJUDA["Quero ajuda"] & BTN_GITHUB["Ver no GitHub"]
    BTN_GITHUB --> GITHUB_LINK["Abre repositório 🔗"]
    BTN_AJUDA --> EM_QUE["Em que posso te ajudar?"]
    EM_QUE --> BTN_DISC["Ver sobre disciplinas"] & BTN_CAL["Calendário Acadêmico"] & BTN_LINKS["Links úteis"] & BTN_FAQ["FAQ"] & BTN_ANA["Análise via histórico"]

    BTN_DISC --> ESC_MZ["Escolha a matriz curricular:"]
    ESC_MZ --> BTN_MZ["Matriz 2023 / Matriz 2026"] & BTN_OPT["Optativas"] & BTN_EXT["Atividades Extensionistas"] & V_MZ["↩ Voltar"]
    BTN_MZ --> NAV_PER["Navegue pelos períodos para acessar as matérias:"]
    NAV_PER --> PER1["1º Período"] & PER_N["... (nº)"] & V_PER["↩ Voltar"]
    PER1 --> SEL_MAT["Escolha uma matéria"]
    SEL_MAT --> MAT_PE["Programação Estruturada"] & MAT_N["..."] & V_MAT["↩ Voltar"]
    MAT_PE --> INFO_MAT["Descrição, professor, carga horária,<br/>oferta, pré-requisitos e o que tranca"]
    INFO_MAT --> BTN_PLAY["Playlist recomendada"] & V_INFO["↩ Voltar"]
    BTN_OPT --> LISTA_OPT["Escolha uma optativa"]
    LISTA_OPT --> INFO_OPT["Mesma tela de disciplina"]
    BTN_EXT --> LISTA_EXT["Escolha uma atividade"]
    LISTA_EXT --> INFO_EXT["Código, carga horária e modalidade"] & BTN_PROJ["Exemplos de projetos extensionistas"]
    BTN_PROJ --> INFO_PROJ["Lista de projetos e suas finalidades"]

    BTN_CAL --> INFO_CAL["Datas importantes do semestre<br/>e dias até o fim"]
    INFO_CAL --> PDF_CAL["Envia .pdf do calendário"]

    BTN_LINKS --> LINKS_TXT["Links úteis:"]
    LINKS_TXT --> BTN_SITE["Site do curso"] & BTN_QUIZ["Quiz Vocacional"]
    BTN_SITE & BTN_QUIZ --> LINK_EXT["Abre o link 🔗"]

    BTN_FAQ --> FAQ_TXT["Perguntas frequentes. Escolha uma:"]
    FAQ_TXT --> BTN_PERG["Pergunta (ex.: Quando é a matrícula?)"] & PERG_N["..."]
    BTN_PERG --> INFO_FAQ["Exibe a pergunta e a resposta"]
    INFO_FAQ --> V_FAQ["↩ Voltar"]

    BTN_ANA --> INFO_ANA["Por favor, envie o seu arquivo PDF do histórico acadêmico."]
    INFO_ANA --> RECEBIDO["O .pdf é recebido"]
    RECEBIDO --> ANALISE["Análise (K-Means)"]

     L_BTN:::botao
     L_TXT:::texto
     L_NEU:::neutro
     WELCOME:::texto
     BTN_AJUDA:::botao
     BTN_GITHUB:::botao
     GITHUB_LINK:::neutro
     EM_QUE:::texto
     BTN_DISC:::botao
     BTN_CAL:::botao
     BTN_LINKS:::botao
     BTN_FAQ:::botao
     BTN_ANA:::botao
     ESC_MZ:::texto
     BTN_MZ:::botao
     BTN_OPT:::botao
     BTN_EXT:::botao
     V_MZ:::neutro
     NAV_PER:::texto
     PER1:::botao
     PER_N:::neutro
     V_PER:::neutro
     SEL_MAT:::texto
     MAT_PE:::botao
     MAT_N:::neutro
     V_MAT:::neutro
     INFO_MAT:::texto
     BTN_PLAY:::botao
     V_INFO:::neutro
     LISTA_OPT:::texto
     INFO_OPT:::texto
     LISTA_EXT:::texto
     INFO_EXT:::texto
     BTN_PROJ:::botao
     INFO_PROJ:::texto
     INFO_CAL:::texto
     PDF_CAL:::neutro
     LINKS_TXT:::texto
     BTN_SITE:::botao
     BTN_QUIZ:::botao
     LINK_EXT:::neutro
     FAQ_TXT:::texto
     BTN_PERG:::botao
     PERG_N:::neutro
     INFO_FAQ:::texto
     V_FAQ:::neutro
     INFO_ANA:::texto
     RECEBIDO:::neutro
     ANALISE:::texto
    classDef botao fill:#FDFBF0,stroke:#C8C49A,color:#3D3A1E
    classDef texto fill:#0F6E56,stroke:#085041,color:#E1F5EE
    classDef neutro fill:#5F5E5A,stroke:#444441,color:#F1EFE8
    style LEGENDA fill:transparent

```

---

<!--- ## 🚀 Getting Started

### Prerequisites

> TBD

### Installation

```bash
# Clone the repository
git clone https://github.com/d-olivr/compbot-ufrrj.git
cd compbot-ufrrj

# Install dependencies
pip install -r requirements.txt
# or
npm install
```

### Configuration

```bash
# Copy the example environment file
cp .env.example .env

# Add your API key and settings
ANTHROPIC_API_KEY=your_key_here
```

### Running

```bash
python main.py
# or
npm start
```

--->

## 📂 Estrutura do Projeto

```
compbot-ufrrj/
├── assets/
│   ├── compbot-header.svg
│   ├── btn-pt-br.svg                 # botão de idioma (PT-BR)
│   └── btn-eng.svg                   # botão de idioma (ENG)
├── data/
│   ├── disciplinas.json              # catálogo: o que cada disciplina é (descrição, professor, playlist...)
│   ├── matrizes/
│   │   ├── 2023.json                 # matriz 2023: em qual período cada disciplina entra
│   │   └── 2026.json                 # matriz 2026
│   ├── extensoes.json                # atividades e projetos extensionistas
│   ├── faq.json                      # perguntas e respostas do FAQ
│   ├── calendario-matriculas-2026-2.pdf   # não versionado (*.pdf no .gitignore)
│   └── ate-2-periodo.csv             # base de referência da análise, não versionada (*.csv no .gitignore)
├── src/
│   ├── bot.py                        # ponto de entrada: python src/bot.py
│   ├── instancia.py                  # objeto do bot (token vindo do .env)
│   ├── dados.py                      # carrega e valida os JSONs; os handlers só usam as funções daqui
│   ├── leitura_tabela.py             # extrai as tabelas do histórico em PDF do SIGAA
│   ├── processamento.py              # extração de texto de PDFs
│   ├── kmean.py                      # análise de desempenho com K-Means
│   └── handlers/
│       ├── menu.py                   # /start, ajuda, links úteis e calendário
│       ├── disciplinas.py            # matriz → período → disciplina e optativas
│       ├── extensao.py               # atividades extensionistas
│       ├── faq.py                    # perguntas frequentes
│       └── historico.py              # análise via histórico
├── .env                              # não versionado: TELEGRAM_TOKEN
├── CONTRIBUTING.md
├── environment.yml
├── LICENSE
├── README.md
└── README.en.md
```

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Se você é aluno da UFRRJ ou só quer ajudar a melhorar o chatbot, abra uma issue ou envie um pull request.

Antes de começar, leia o **[CONTRIBUTING.md](CONTRIBUTING.md)**.

Você não precisa saber Python pra ajudar. Boa parte do conteúdo do bot está em arquivos JSON na pasta `data/`:

- `data/disciplinas.json`: descrição, professor, playlist e pré-requisitos das disciplinas
- `data/faq.json`: perguntas frequentes e respostas
- `data/extensoes.json`: atividades e projetos extensionistas

---

## 👥 Colaboradores

Desenvolvido como parte de um programa de iniciação científica (*Iniciação Científica*) na **UFRRJ - Universidade Federal Rural do Rio de Janeiro**.

<div align="center">
  <a href="https://github.com/d-olivr/compbot-ufrrj/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=d-olivr/compbot-ufrrj" />
  </a>
</div>


---

## 📄 Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.
