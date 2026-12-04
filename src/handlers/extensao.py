"""Atividades Extensionistas (aba dentro de "Dicas das disciplinas").

callback_data usado aqui:
    extensao              lista de atividades extensionistas
    ae|<codigo>           tela da atividade
    ae-projetos           exemplos de projetos/ações extensionistas
"""
from telebot import types

from instancia import bot
import dados


def menu_extensao():
    markup = types.InlineKeyboardMarkup(row_width=1)
    for a in dados.listar_atividades_extensionistas():
        markup.add(types.InlineKeyboardButton(a["nome"], callback_data=f"ae|{a['codigo']}"))
    if dados.listar_projetos_extensionistas():
        markup.add(types.InlineKeyboardButton("📋 Exemplos de projetos extensionistas", callback_data="ae-projetos"))
    markup.add(types.InlineKeyboardButton("⬅️ Voltar", callback_data="dicas-disciplina"))
    return markup


def _voltar():
    return types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Voltar", callback_data="extensao"))


@bot.callback_query_handler(func=lambda call: call.data == "extensao")
def callback_extensao(call):
    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        "🤝 Atividades Extensionistas. Escolha uma atividade:",
        call.message.chat.id, call.message.message_id,
        reply_markup=menu_extensao(),
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("ae|"))
def callback_atividade(call):
    bot.answer_callback_query(call.id)
    a = dados.get_atividade_extensionista(call.data.split("|")[1])
    if a is None:
        bot.edit_message_text("Não encontrei essa atividade 😕", call.message.chat.id,
                              call.message.message_id, reply_markup=_voltar())
        return
    texto = "\n".join([
        f"🤝 **{a['nome']}**",
        "",
        f"**Código:** {a['codigo']}",
        f"**Carga horária:** {a['carga_horaria']}h",
        f"**Modalidade:** {a['modalidade']}",
    ])
    bot.edit_message_text(texto, call.message.chat.id, call.message.message_id,
                          reply_markup=_voltar(), parse_mode="Markdown")


@bot.callback_query_handler(func=lambda call: call.data == "ae-projetos")
def callback_projetos(call):
    bot.answer_callback_query(call.id)
    linhas = ["📋 **Exemplos de projetos e ações extensionistas do curso**", ""]
    linhas += [f"• **{p['nome']}**: {p['finalidade']}" for p in dados.listar_projetos_extensionistas()]
    bot.edit_message_text("\n".join(linhas), call.message.chat.id, call.message.message_id,
                          reply_markup=_voltar(), parse_mode="Markdown")
