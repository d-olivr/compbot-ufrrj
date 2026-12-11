"""carrega o catálogo/modulos de disciplinas e as matrizes curriculares.

data/disciplinas.json     catálogo único: o que a disciplina É (nome, descrição,
                          professor, playlist, carga horária, quando costuma ser oferecida,
                          pré-requisitos e as matérias que ela tranca)
data/matrizes/*.json      cada matriz só diz ONDE a disciplina entra: o período
                          (e o que for diferente naquela matriz)

explicando como funciona:
handlers nao leem os jsons direto, eles usam as funções daqui, que devolvem
a disciplina já "juntada" (catálogo + dados da matriz).

qualquer campo do catálogo pode ser sobrescrito dentro da matriz, se for diferente naquela matriz
(ex.: se carga_horaria ou pre_requisitos não são os mesmos na matriz de 2020 e de 2023, é só sobrescrever no respectivo json).

se algum json estiver com erro, bot nem sobe. assim dá pra ver qual é o problema
"""
import json
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent.parent / "data"
PASTA_MATRIZES = PASTA_DADOS / "matrizes"


def _ler_json(caminho):
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def _carregar_catalogo():
    lista = _ler_json(PASTA_DADOS / "disciplinas.json")["disciplinas"]
    ids = [d["id"] for d in lista]
    repetidos = {i for i in ids if ids.count(i) > 1}
    if repetidos:
        raise ValueError(f"[disciplinas.json] ids repetidos: {repetidos}")
    catalogo = {d["id"]: d for d in lista}
    for d in lista:
        for campo in ("pre_requisitos", "tranca"):
            for ref in d.get(campo, []):
                if ref not in catalogo:
                    raise ValueError(f"[disciplinas.json] '{d['id']}' tem '{ref}' em {campo}, mas esse id não existe")
    return catalogo


def _carregar_matrizes():
    matrizes = {}
    for caminho in sorted(PASTA_MATRIZES.glob("*.json")):
        matriz = _ler_json(caminho)
        matrizes[matriz["id"]] = matriz
    if not matrizes:
        raise FileNotFoundError(f"nenhuma matriz encontrada em {PASTA_MATRIZES}")
    return matrizes


def _validar(catalogo, matrizes):
    for mid, matriz in matrizes.items():
        ids = [d["id"] for d in matriz["disciplinas"]]
        repetidos = {i for i in ids if ids.count(i) > 1}
        if repetidos:
            raise ValueError(f"[{mid}] ids repetidos: {repetidos}")

        imagem = matriz.get("imagem")                                      # pega o nome da imagem, se houver
        if imagem and not (PASTA_MATRIZES / imagem).exists():              
            raise FileNotFoundError(f"[{mid}] imagem '{imagem}' não existe em {PASTA_MATRIZES}")  # se não existir, lança um erro

        for entrada in matriz["disciplinas"]:
            if entrada["id"] not in catalogo:
                raise ValueError(f"[{mid}] '{entrada['id']}' não existe em disciplinas.json")
            # pré-requisitos vêm do catálogo (a matriz pode sobrescrever)
            juntada = {**catalogo[entrada["id"]], **entrada}
            for pre in juntada.get("pre_requisitos", []):
                if pre not in ids:
                    raise ValueError(f"[{mid}] '{entrada['id']}' tem pré-requisito que não está na matriz: '{pre}'")


CATALOGO = _carregar_catalogo()
MATRIZES = _carregar_matrizes()
_validar(CATALOGO, MATRIZES)


# ---------------- CONSULTAS ----------------

def _juntar(entrada):
    """Catálogo + dados da matriz (a matriz tem prioridade)."""
    return {**CATALOGO[entrada["id"]], **entrada}


def listar_matrizes():
    """[(id, nome), ...]"""
    return [(m["id"], m["nome"]) for m in MATRIZES.values()]


def total_periodos(matriz_id):
    return MATRIZES[matriz_id].get("total_periodos", 8)


def mensagem_periodo(matriz_id, periodo):
    """aviso extra do período (ex.: optativas sugeridas), ou None."""
    return MATRIZES[matriz_id].get("mensagens_periodo", {}).get(str(periodo))


def mensagem_periodo(matriz_id, periodo):
    """aviso extra do período (ex.: optativas sugeridas), ou None."""
    return MATRIZES[matriz_id].get("mensagens_periodo", {}).get(str(periodo))


def imagem_matriz(matriz_id):                                              
    """caminho da imagem da matriz completa, ou None se a matriz não tiver imagem."""   
    nome = MATRIZES[matriz_id].get("imagem")                               
    return PASTA_MATRIZES / nome if nome else None                        


def disciplinas_da_matriz(matriz_id):
    return [_juntar(e) for e in MATRIZES[matriz_id]["disciplinas"]]


def disciplinas_do_periodo(matriz_id, periodo):
    return [d for d in disciplinas_da_matriz(matriz_id) if d.get("periodo") == periodo]


def get_disciplina(matriz_id, disc_id):
    """None se a disciplina não faz parte dessa matriz."""
    for entrada in MATRIZES[matriz_id]["disciplinas"]:
        if entrada["id"] == disc_id:
            return _juntar(entrada)
    return None


def pre_requisitos(matriz_id, disc_id):
    """disciplinas que precisam ser cursadas antes, nessa matriz"""
    disc = get_disciplina(matriz_id, disc_id)
    return [get_disciplina(matriz_id, p) for p in disc.get("pre_requisitos", [])]


def dependentes(matriz_id, disc_id):
    """disciplinas que têm essa materia como pré-requisito, nessa matriz"""
    return [d for d in disciplinas_da_matriz(matriz_id)
            if disc_id in d.get("pre_requisitos", [])]

# ---------------- OPTATIVAS ----------------
# optativa = disciplina que está sem período (periodo nulo) em alguma matriz.
# aqui não depende de matriz: os dados vêm só do catálogo.

def listar_optativas():
    ids = {e["id"] for m in MATRIZES.values() for e in m["disciplinas"] if e.get("periodo") is None}
    return sorted((CATALOGO[i] for i in ids), key=lambda d: d["nome"])


def get_optativa(disc_id):
    """None se não for optativa."""
    for d in listar_optativas():
        if d["id"] == disc_id:
            return d
    return None


def pre_requisitos_catalogo(disc_id):
    return [CATALOGO[p] for p in CATALOGO[disc_id].get("pre_requisitos", []) if p in CATALOGO]


def tranca_catalogo(disc_id):
    return [CATALOGO[t] for t in CATALOGO[disc_id].get("tranca", []) if t in CATALOGO]


# ---------------- ATIVIDADES EXTENSIONISTAS ----------------
# data/extensoes.json: "atividades" (componentes de extensão do SIGAA) e
# "projetos" (exemplos de projetos/ações extensionistas do curso).

EXTENSOES = _ler_json(PASTA_DADOS / "extensoes.json")


def listar_atividades_extensionistas():
    return EXTENSOES["atividades"]


def get_atividade_extensionista(codigo):
    """None se o código não existir."""
    for a in EXTENSOES["atividades"]:
        if a["codigo"] == codigo:
            return a
    return None


def listar_projetos_extensionistas():
    return EXTENSOES.get("projetos", [])

# ---------------- FAQ ----------------
# data/faq.json: lista "perguntas", cada uma com id, pergunta e resposta.
# a ordem do arquivo é a ordem dos botões no bot.

def _carregar_faq():
    lista = _ler_json(PASTA_DADOS / "faq.json")["perguntas"]
    for p in lista:
        for campo in ("id", "pergunta", "resposta"):
            if not p.get(campo):
                raise ValueError(f"[faq.json] pergunta sem '{campo}': {p}")
        # resposta pode ser string ou lista de linhas
        if isinstance(p["resposta"], list):
            p["resposta"] = "\n".join(p["resposta"])
    ids = [p["id"] for p in lista]
    repetidos = {i for i in ids if ids.count(i) > 1}
    if repetidos:
        raise ValueError(f"[faq.json] ids repetidos: {repetidos}")
    return lista


FAQ = _carregar_faq()


def listar_faq():
    return FAQ


def get_pergunta_faq(faq_id):
    """None se o id não existir."""
    for p in FAQ:
        if p["id"] == faq_id:
            return p
    return None