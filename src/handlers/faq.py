"""FAQ (perguntas frequentes), lido de data/faq.json.

callback_data usado aqui:
    faq           lista de perguntas
    fq|<id>       pergunta + resposta
"""
from telebot import types

from instancia import bot
import dados


def menu_faq():
    markup = types.InlineKeyboardMarkup(row_width=1)
    for p in dados.listar_faq():
        markup.add(types.InlineKeyboardButton(p["pergunta"], callback_data=f"fq|{p['id']}"))
    markup.add(types.InlineKeyboardButton("⬅️ Voltar", callback_data="ajuda"))
    return markup


def _voltar():
    return types.InlineKeyboardMarkup().add(types.InlineKeyboardButton("⬅️ Voltar", callback_data="faq"))


@bot.callback_query_handler(func=lambda call: call.data == "faq")
def callback_faq(call):
    bot.answer_callback_query(call.id)
    bot.edit_message_text(
        "❓ Perguntas frequentes. Escolha uma:",
        call.message.chat.id, call.message.message_id,
        reply_markup=menu_faq(),
    )


@bot.callback_query_handler(func=lambda call: call.data.startswith("fq|"))
def callback_pergunta(call):
    bot.answer_callback_query(call.id)
    p = dados.get_pergunta_faq(call.data.split("|")[1])
    if p is None:
        bot.edit_message_text("Não encontrei essa pergunta 😕", call.message.chat.id,
                              call.message.message_id, reply_markup=_voltar())
        return
    texto = f"**{p['pergunta']}**\n\n{p['resposta']}"
    bot.edit_message_text(texto, call.message.chat.id, call.message.message_id,
                          reply_markup=_voltar(), parse_mode="Markdown")