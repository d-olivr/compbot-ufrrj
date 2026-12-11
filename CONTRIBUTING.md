# Contribuindo com o CompBot UFRRJ

Obrigado por querer ajudar! O CompBot é um bot do Telegram para estudantes de Ciência da Computação da UFRRJ, e a maior parte das contribuições úteis vem de quem cursa (ou já cursou) o curso: matéria com dado desatualizado, pré-requisito errado, playlist que saiu do ar, ideia de funcionalidade.

Você não precisa saber programar para contribuir. Corrigir os dados em `data/` já ajuda muito.

## Formas de contribuir

- **Abrir uma issue**: bug, dado errado ou desatualizado ou sugestão de funcionalidade.
- **Corrigir ou atualizar dados**: matérias, matrizes, atividades extensionistas (veja [Mexendo nos dados](#mexendo-nos-dados)).
- **Mexer no código**: novos handlers, melhorias na análise de histórico, correções.

Se a mudança for grande, abra uma [issue](https://github.com/d-olivr/compbot-ufrrj/issues) antes para que a gente possa combinar o caminho juntos. Assim ninguém perde tempo com um PR que não vai ser aceito.

## Preparando o ambiente

Pré-requisito: Python 3.13 (no `environment.yml` usamos conda, mas pip funciona também).

```bash
# 1. faça o fork e clone
git clone https://github.com/<seu-usuario>/compbot-ufrrj.git
cd compbot-ufrrj

# 2. crie o ambiente
conda env create -f environment.yml
conda activate compbot-ufrrj
```

Para rodar o bot você precisa de um token próprio do Telegram:

1. Converse com o [@BotFather](https://t.me/BotFather) e crie um bot de teste com `/newbot`.
2. Crie um arquivo `.env` **na raiz** do projeto:

   ```
   TELEGRAM_TOKEN=seu_token_aqui
   ```

3. Rode sempre **da raiz do repositório**:

   ```bash
   python src/bot.py
   ```

> ⚠️ **Nunca** faça commit do `.env` nem do token. Justamente para prevenir isso, adicionamos `.env` já está no `.gitignore`. Se vazar um token, revogue pelo BotFather.

## Como o projeto está organizado

```
compbot-ufrrj/
├── data/
│   ├── disciplinas.json     # catálogo único de disciplinas
│   ├── matrizes/            # uma matriz por arquivo (2023.json, 2026.json...)
│   └── extensoes.json       # atividades e projetos extensionistas
└── src/
    ├── bot.py               # ponto de entrada
    ├── instancia.py         # objeto do bot (token vem do .env)
    ├── dados.py             # carrega e valida os JSONs, expõe as consultas
    ├── handlers/            # menus e callbacks do Telegram
    │   ├── menu.py
    │   ├── disciplinas.py
    │   ├── extensao.py
    │   └── historico.py
    ├── leitura_tabela.py    # extrai tabelas do PDF do histórico
    ├── processamento.py     # extração de texto de PDF
    └── kmean.py             # análise do histórico (K-Means)
```

Seguimos duas regras principais no código:

- **Os handlers não leem os JSONs direto.** Eles usam as funções de `src/dados.py`, que já devolvem a disciplina "juntada" (catálogo + dados da matriz).
- **O bot é a fonte única de validação dos dados.** Se algum JSON estiver errado, o `dados.py` levanta um erro com a mensagem do problema e o bot nem sobe. Use isso a seu favor: rode o bot depois de mexer nos dados.

## Mexendo nos dados

### Catálogo (`data/disciplinas.json`)

Descreve o que a disciplina **é**. Cada item tem:

| Campo | O que é |
|---|---|
| `id` | identificador único, em minúsculas e com hífens (ex.: `estruturas-de-dados-1`) |
| `codigo` | código no SIGAA (ex.: `TN711`) |
| `nome`, `emoji`, `descricao` | o que aparece no bot |
| `professor`, `contato`, `playlist` | informações opcionais (use `""` se não houver) |
| `carga_horaria` | em horas |
| `oferta` | lista, ex.: `["1º semestre", "2º semestre"]` |
| `pre_requisitos` | lista de `id`s |
| `tranca` | lista de `id`s das matérias que essa disciplina destranca |

### Matrizes (`data/matrizes/*.json`)

Dizem **onde** a disciplina entra: o `periodo`. Uma disciplina com `"periodo": null` é tratada como **optativa**.

Qualquer campo do catálogo pode ser sobrescrito dentro da matriz, caso seja diferente naquela matriz (por exemplo, `carga_horaria` ou `pre_requisitos`). Para uma matriz nova, basta adicionar um arquivo em `data/matrizes/` com `id`, `nome`, `total_periodos`, `mensagens_periodo` (opcional) e a lista `disciplinas`.

### Regras que o bot valida na inicialização

- `id`s não podem se repetir (no catálogo nem dentro de uma matriz).
- Todo `id` citado em `pre_requisitos` e `tranca` precisa existir no catálogo.
- Toda disciplina listada numa matriz precisa existir no catálogo.
- Os pré-requisitos de uma disciplina precisam estar **na mesma matriz**.

**Ao remover uma disciplina**, tire o `id` dela também dos campos `tranca` e `pre_requisitos` das outras, e das matrizes. Caso contrário o bot não sobe.

## Mexendo no código

- Siga o estilo que já existe: comentários e mensagens do bot são sempre em português, código simples e direto.
- Cada arquivo de `handlers/` registra seus callbacks ao ser importado. Se criar um handler novo, importe o módulo em `src/bot.py`. 
- O `callback_data` do Telegram tem **limite de 64 bytes**. O padrão usado é separar os campos com `|` (ex.: `mt|<matriz>|<id>`). Documente os novos `callback_data` no cabeçalho do módulo, como já é feito em `handlers/disciplinas.py`.
- Atenção com o histórico acadêmico: o PDF enviado por estudantes contém dados pessoais. **Não** faça commits de PDFs, CSVs ou qualquer arquivo gerado a partir de históricos reais (`*.pdf` e `*.csv` já estão no `.gitignore`), e não adicione logs que imprimam o conteúdo.

### Testando

Ainda não temos testes automatizados, então teste na mão:

1. Rode `python src/bot.py` e confirme que o bot sobe (isso já valida os JSONs).
2. No Telegram, percorra o fluxo que você alterou, de ponta a ponta, incluindo os botões de voltar.
3. Descreva no PR o que você testou.

## Fluxo de contribuição

1. Faça um fork e crie uma branch a partir da `main`:

   ```bash
   git checkout -b feature/nome-curto
   ```

   Para correções, pode usar `fix/nome-curto`; para dados, `dados/nome-curto`.

2. Faça commits pequenos e com mensagens claras, dizendo o que mudou. Se puder, utilize [conventional commits ](https://www.conventionalcommits.org/en/v1.0.0/) (ex.: `fix: corrige pré-requisito de Compiladores na matriz 2023`).
3. Envie a branch para o seu fork e abra um Pull Request para a `main`.
4. No PR, explique **o que** mudou e **por quê**. Se mexeu em dados, cite a fonte (matriz curricular oficial, SIGAA, ementa, etc.).
5. Mantenha o PR focado: uma mudança por PR é mais fácil de revisar.

### Checklist pra verificar antes de abrir um PR

- [ ] O bot sobe sem erro (`python src/bot.py`)
- [ ] Testei o fluxo alterado no Telegram
- [ ] Se mexi em dados, informei a fonte
- [ ] Não incluí token, `.env`, PDFs ou dados pessoais

## Dúvidas

Abra uma issue com a sua pergunta. Toda ajuda é bem-vinda, inclusive feedback sobre o que está confuso neste guia.

Ao contribuir, você concorda que sua contribuição será licenciada sob a [Licença MIT](LICENSE) do projeto.
