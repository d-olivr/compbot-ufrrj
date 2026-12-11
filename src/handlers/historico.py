"""Análise via histórico acadêmico (PDF do SIGAA)."""
import os

import pandas as pd
from telebot import types

from instancia import bot
from leitura_tabela import extrair_tabelas_sigaa
from kmean import analisar_historico


def _voltar():
    return types.InlineKeyboardMarkup().add(
        types.InlineKeyboardButton("⬅️ Voltar", callback_data="ajuda")
    )


# ANÁLISE DE HISTÓRICO
@bot.callback_query_handler(func=lambda call: call.data == "analise-historico")
def callback_analise_historico(call):
    bot.answer_callback_query(call.id)

    msg = bot.edit_message_text(
        "📄 **Análise via Histórico**\n\nPor favor, envie o seu arquivo PDF do histórico acadêmico obtido pelo SIGAA.",
        call.message.chat.id,
        call.message.message_id,
        reply_markup=_voltar(),
        parse_mode="Markdown"
    )

    bot.register_next_step_handler(msg, processar_upload_historico)


def processar_upload_historico(message):
    chat_id = message.chat.id

    # VERIFICAÇÃO ARQUIVO
    if message.content_type != 'document' or message.document.mime_type != 'application/pdf':
        bot.reply_to(message, "❌ Isso não parece um arquivo PDF. Operação cancelada.", reply_markup=_voltar())
        return

    bot.reply_to(message, "📥 Recebi o PDF! Processando as tabelas, isso pode levar alguns segundos...")

    caminho_local = f"historico_{chat_id}.pdf"
    arquivo_csv = arquivo_xlsx = None

    try:
        file_info = bot.get_file(message.document.file_id)
        downloaded_file = bot.download_file(file_info.file_path)

        with open(caminho_local, 'wb') as f:
            f.write(downloaded_file)

        # Chama a função lá do leitura_tabela.py
        arquivo_csv, arquivo_xlsx = extrair_tabelas_sigaa(caminho_local)

        if arquivo_csv and arquivo_xlsx:
            # Lê o CSV gerado e joga no KMeans
            df_historico = pd.read_csv(arquivo_csv)
            resultado_analise = analisar_historico(df_historico)

            bot.send_message(chat_id, "✅ **Histórico extraído com sucesso!** Aqui estão os seus arquivos:")
            bot.send_message(chat_id, resultado_analise, parse_mode="Markdown")

            with open(arquivo_xlsx, 'rb') as doc_xlsx:
                bot.send_document(chat_id, doc_xlsx)

            # o botão voltar vai no último item enviado
            with open(arquivo_csv, 'rb') as doc_csv:
                bot.send_document(chat_id, doc_csv, reply_markup=_voltar())
        else:
            bot.send_message(chat_id, "⚠️ Não consegui encontrar nenhuma tabela reconhecível neste PDF.",
                             reply_markup=_voltar())

    except Exception as e:
        print(f"ERRO NO PROCESSAMENTO DO PDF: {e}")
        bot.send_message(chat_id, "❌ Ocorreu um erro interno ao tentar ler o histórico.",
                         reply_markup=_voltar())

    finally:
        # Faxina! roda em qualquer caminho (sucesso, tabela não encontrada ou erro)
        for caminho in (caminho_local, arquivo_csv, arquivo_xlsx):
            if caminho and os.path.exists(caminho):
                os.remove(caminho)