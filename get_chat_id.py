"""Mostra o seu chat_id do Telegram.

1. Mande qualquer mensagem (ex.: "oi") para o seu bot no Telegram.
2. Rode: python get_chat_id.py SEU_TOKEN
"""

import json
import sys
import urllib.request

if len(sys.argv) != 2:
    raise SystemExit("Uso: python get_chat_id.py SEU_TOKEN")

url = f"https://api.telegram.org/bot{sys.argv[1]}/getUpdates"
with urllib.request.urlopen(url, timeout=30) as resp:
    data = json.load(resp)

chats = {}
for update in data.get("result", []):
    msg = update.get("message") or update.get("edited_message") or {}
    chat = msg.get("chat")
    if chat:
        chats[chat["id"]] = chat.get("first_name") or chat.get("title") or ""

if not chats:
    print("Nenhuma mensagem encontrada. Mande um 'oi' para o bot e rode de novo.")
for chat_id, name in chats.items():
    print(f"chat_id: {chat_id}  ({name})")
