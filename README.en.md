<div align="center">
<p align="center">
  <img src="assets/compbot-header.svg" alt="CompBot UFRRJ - Academic Chatbot for Computer Science students at UFRRJ" width="100%">
</p>

<p align="center">
  <a href="README.md"><img src="assets/btn-pt-br.svg" alt="PT-BR" height="34"></a>
  <a href="README.en.md"><img src="assets/btn-eng.svg" alt="ENG" height="34"></a>
</p>

[![Python](https://img.shields.io/badge/Python-3.13.5-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![pyTelegramBotAPI](https://img.shields.io/badge/pyTelegramBotAPI-4.33-2CA5E0?style=flat-square&logo=telegram&logoColor=white)](https://github.com/eternnoir/pyTelegramBotAPI)
[![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.27.2.3-CC2936?style=flat-square&logo=artifexsoftware&logoColor=white)](https://pymupdf.readthedocs.io)
[![Status](https://img.shields.io/badge/Status-In_Development-brightgreen?style=flat-square)]()

</div>

## 📌 About
<div align="center">
  <p>
    <b>CompBot UFRRJ</b> is a Telegram chatbot designed to support students of the Computer Science program at the Universidade Federal Rural do Rio de Janeiro (UFRRJ). It helps students make informed decisions about course enrollment, understand prerequisite chains, plan their semester, and stay on track toward graduation.
  </p>
</div>

---

## 🌐 Features

- **Course Browsing** — by curriculum (2023 and 2026), by semester, plus electives. Each course shows its description, professor, workload, offering, prerequisites, what it blocks, and a recommended playlist
- **Academic Calendar** — key enrollment dates, a countdown to the end of the semester, and the calendar PDF
- **Extension Activities** — the program's extension components (code, workload, and mode) and examples of extension projects
- **FAQ** — frequently asked questions about enrollment, courses, documents, and extension
- **Useful Links** — the program's website and the Vocational Quiz
- **Transcript Analysis** — send your SIGAA transcript PDF and the bot compares your performance in early courses with other students' using K-Means
- **Button-based Interface in Portuguese** — no need to navigate complex academic portals :)
- **JSON-driven Content** — courses, curricula, extension, and FAQ live in `data/`, so content can be updated without touching Python code

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python |
| Frontend | Telegram (pyTelegramBotAPI) |
| PDF reading | pdfplumber, PyMuPDF |
| Data analysis | pandas, scikit-learn (K-Means) |
| Data | UFRRJ official curriculum & course catalogue, stored as JSON |

---

## Navigation Flow

> The bot's interface is in Portuguese; the labels below are translated for reference.

```mermaid

%%{init: {'theme': 'dark'}}%%
flowchart TB
 subgraph LEGEND["Legend"]
        L_BTN["Button"]
        L_TXT["Text shown on screen"]
        L_NEU["Neutral element"]
  end

    WELCOME["Welcome to CompBot UFRRJ!<br/>Choose an option:"] --> BTN_HELP["I need help"] & BTN_GITHUB["View on GitHub"]
    BTN_GITHUB --> GITHUB_LINK["Opens repository 🔗"]
    BTN_HELP --> HOW_HELP["How can I help you?"]
    HOW_HELP --> BTN_COURSES["About courses"] & BTN_CAL["Academic Calendar"] & BTN_LINKS["Useful links"] & BTN_FAQ["FAQ"] & BTN_ANA["Transcript analysis"]

    BTN_COURSES --> CHOOSE_CUR["Choose the curriculum:"]
    CHOOSE_CUR --> BTN_CUR["Curriculum 2023 / Curriculum 2026"] & BTN_ELEC["Electives"] & BTN_EXT["Extension Activities"] & B_CUR["↩ Back"]
    BTN_CUR --> NAV_SEM["Browse the semesters to find your courses:"]
    NAV_SEM --> SEM1["1st Semester"] & SEM_N["... (nth)"] & B_SEM["↩ Back"]
    SEM1 --> SEL_COURSE["Choose a course"]
    SEL_COURSE --> COURSE_PE["Structured Programming"] & COURSE_N["..."] & B_COURSE["↩ Back"]
    COURSE_PE --> INFO_COURSE["Description, professor, workload,<br/>offering, prerequisites and what it blocks"]
    INFO_COURSE --> BTN_PLAY["Recommended playlist"] & B_INFO["↩ Back"]
    BTN_ELEC --> LIST_ELEC["Choose an elective"]
    LIST_ELEC --> INFO_ELEC["Same course screen"]
    BTN_EXT --> LIST_EXT["Choose an activity"]
    LIST_EXT --> INFO_EXT["Code, workload and mode"] & BTN_PROJ["Examples of extension projects"]
    BTN_PROJ --> INFO_PROJ["List of projects and their purposes"]

    BTN_CAL --> INFO_CAL["Key dates of the semester<br/>and days until the end"]
    INFO_CAL --> PDF_CAL["Sends the calendar .pdf"]

    BTN_LINKS --> LINKS_TXT["Useful links:"]
    LINKS_TXT --> BTN_SITE["Program website"] & BTN_QUIZ["Vocational Quiz"]
    BTN_SITE & BTN_QUIZ --> LINK_EXT["Opens the link 🔗"]

    BTN_FAQ --> FAQ_TXT["Frequently asked questions. Choose one:"]
    FAQ_TXT --> BTN_Q["Question (e.g. When is enrollment?)"] & Q_N["..."]
    BTN_Q --> INFO_FAQ["Shows the question and its answer"]
    INFO_FAQ --> B_FAQ["↩ Back"]

    BTN_ANA --> INFO_ANA["Please send your academic transcript PDF."]
    INFO_ANA --> RECEIVED["The .pdf is received"]
    RECEIVED --> ANALYSIS["Analysis (K-Means)"]

     L_BTN:::button
     L_TXT:::text
     L_NEU:::neutral
     WELCOME:::text
     BTN_HELP:::button
     BTN_GITHUB:::button
     GITHUB_LINK:::neutral
     HOW_HELP:::text
     BTN_COURSES:::button
     BTN_CAL:::button
     BTN_LINKS:::button
     BTN_FAQ:::button
     BTN_ANA:::button
     CHOOSE_CUR:::text
     BTN_CUR:::button
     BTN_ELEC:::button
     BTN_EXT:::button
     B_CUR:::neutral
     NAV_SEM:::text
     SEM1:::button
     SEM_N:::neutral
     B_SEM:::neutral
     SEL_COURSE:::text
     COURSE_PE:::button
     COURSE_N:::neutral
     B_COURSE:::neutral
     INFO_COURSE:::text
     BTN_PLAY:::button
     B_INFO:::neutral
     LIST_ELEC:::text
     INFO_ELEC:::text
     LIST_EXT:::text
     INFO_EXT:::text
     BTN_PROJ:::button
     INFO_PROJ:::text
     INFO_CAL:::text
     PDF_CAL:::neutral
     LINKS_TXT:::text
     BTN_SITE:::button
     BTN_QUIZ:::button
     LINK_EXT:::neutral
     FAQ_TXT:::text
     BTN_Q:::button
     Q_N:::neutral
     INFO_FAQ:::text
     B_FAQ:::neutral
     INFO_ANA:::text
     RECEIVED:::neutral
     ANALYSIS:::text
    classDef button fill:#FDFBF0,stroke:#C8C49A,color:#3D3A1E
    classDef text fill:#0F6E56,stroke:#085041,color:#E1F5EE
    classDef neutral fill:#5F5E5A,stroke:#444441,color:#F1EFE8
    style LEGEND fill:transparent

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

## 📂 Project Structure

```
compbot-ufrrj/
├── assets/
│   ├── compbot-header.svg
│   ├── btn-pt-br.svg                 # language button (PT-BR)
│   └── btn-eng.svg                   # language button (ENG)
├── data/
│   ├── disciplinas.json              # catalogue: what each course is (description, professor, playlist...)
│   ├── matrizes/
│   │   ├── 2023.json                 # 2023 curriculum: which semester each course belongs to
│   │   └── 2026.json                 # 2026 curriculum
│   ├── extensoes.json                # extension activities and projects
│   ├── faq.json                      # FAQ questions and answers
│   ├── calendario-matriculas-2026-2.pdf   # not versioned (*.pdf in .gitignore)
│   └── ate-2-periodo.csv             # reference dataset for the analysis, not versioned (*.csv in .gitignore)
├── src/
│   ├── bot.py                        # entry point: python src/bot.py
│   ├── instancia.py                  # bot instance (token loaded from .env)
│   ├── dados.py                      # loads and validates the JSON files; handlers only use its functions
│   ├── leitura_tabela.py             # extracts tables from the SIGAA transcript PDF
│   ├── processamento.py              # PDF text extraction
│   ├── kmean.py                      # performance analysis with K-Means
│   └── handlers/
│       ├── menu.py                   # /start, help, useful links and calendar
│       ├── disciplinas.py            # curriculum → semester → course, and electives
│       ├── extensao.py               # extension activities
│       ├── faq.py                    # frequently asked questions
│       └── historico.py              # transcript analysis
├── .env                              # not versioned: TELEGRAM_TOKEN
├── CONTRIBUTING.md
├── environment.yml
├── LICENSE
├── README.md
└── README.en.md
```

---

## 🤝 Contributing

Contributions are welcome! If you are a UFRRJ student or just want to help improve the chatbot, feel free to open an issue or submit a pull request.

Before you start, please read the **[CONTRIBUTING.md](CONTRIBUTING.md)**.

You don't need to know Python to help. Much of the bot's content lives in JSON files inside `data/`:

- `data/disciplinas.json`: course descriptions, professors, playlists, and prerequisites
- `data/faq.json`: frequently asked questions and answers
- `data/extensoes.json`: extension activities and projects

---

## 👥 Collaborators

Built as part of an undergraduate research program (*Iniciação Científica*) at **UFRRJ - Universidade Federal Rural do Rio de Janeiro**.

<div align="center">
  <a href="https://github.com/d-olivr/compbot-ufrrj/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=d-olivr/compbot-ufrrj" />
  </a>
</div>


---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
