"""Envia uma questão da AWS Cloud Practitioner (CLF-C02) como quiz no Telegram.

Uso:
  python send_question.py            # envia a questão do horário atual
  python send_question.py --dry-run  # mostra a questão sem enviar
  python send_question.py --validate # confere o banco de questões
  python send_question.py --index 5  # envia a questão de número 5

Variáveis de ambiente: TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID.
"""

import argparse
import json
import os
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

QUESTIONS_FILE = Path(__file__).with_name("questions.json")
SLOT_SECONDS = 20 * 60  # uma questão a cada 20 minutos

# Limites da API do Telegram para enquetes
MAX_QUESTION = 300
MAX_OPTION = 100
MAX_EXPLANATION = 200


def load_questions():
    with QUESTIONS_FILE.open(encoding="utf-8") as f:
        return json.load(f)


def format_question(item, number, total):
    return f"[{item['d']}] #{number}/{total}\n{item['q']}"


def validate(questions):
    errors = []
    seen = set()
    total = len(questions)
    for i, item in enumerate(questions, 1):
        for key in ("d", "q", "o", "c", "e"):
            if key not in item:
                errors.append(f"#{i}: falta o campo '{key}'")
        if errors and errors[-1].startswith(f"#{i}:"):
            continue
        text = format_question(item, i, total)
        if len(text) > MAX_QUESTION:
            errors.append(f"#{i}: pergunta com {len(text)} caracteres (máx {MAX_QUESTION})")
        if not 2 <= len(item["o"]) <= 10:
            errors.append(f"#{i}: precisa de 2 a 10 alternativas")
        for opt in item["o"]:
            if len(opt) > MAX_OPTION:
                errors.append(f"#{i}: alternativa com {len(opt)} caracteres: {opt[:40]}...")
        if len(set(item["o"])) != len(item["o"]):
            errors.append(f"#{i}: alternativas repetidas")
        if not 0 <= item["c"] < len(item["o"]):
            errors.append(f"#{i}: índice da resposta correta inválido")
        if len(item["e"]) > MAX_EXPLANATION:
            errors.append(f"#{i}: explicação com {len(item['e'])} caracteres (máx {MAX_EXPLANATION})")
        if item["q"] in seen:
            errors.append(f"#{i}: pergunta duplicada")
        seen.add(item["q"])
    return errors


def pick_index(total, now=None):
    """Escolhe a questão do horário atual.

    Cada bloco de 20 minutos é um "slot". As questões são embaralhadas a cada
    ciclo completo, então todas aparecem uma vez antes de qualquer repetição.
    """
    slot = int((now or time.time()) // SLOT_SECONDS)
    cycle, position = divmod(slot, total)
    order = list(range(total))
    random.Random(cycle).shuffle(order)
    return order[position], slot


def build_poll(item, index, total, seed):
    options = list(item["o"])
    correct_text = options[item["c"]]
    random.Random(seed).shuffle(options)  # muda a ordem para não decorar a posição
    return {
        "question": format_question(item, index + 1, total),
        "options": options,
        "correct": options.index(correct_text),
        "explanation": item["e"],
    }


def send_poll(token, chat_id, poll):
    payload = {
        "chat_id": chat_id,
        "question": poll["question"],
        "options": json.dumps([{"text": o} for o in poll["options"]], ensure_ascii=False),
        "type": "quiz",
        "correct_option_id": poll["correct"],
        "explanation": poll["explanation"],
        "is_anonymous": "false",
    }
    data = urllib.parse.urlencode(payload).encode("utf-8")
    url = f"https://api.telegram.org/bot{token}/sendPoll"
    try:
        with urllib.request.urlopen(url, data=data, timeout=30) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        raise SystemExit(f"Erro do Telegram ({e.code}): {body}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--validate", action="store_true")
    parser.add_argument("--index", type=int, help="número da questão (começa em 1)")
    parser.add_argument("--random", action="store_true", help="sorteia uma questão diferente da do horário")
    args = parser.parse_args()

    questions = load_questions()
    total = len(questions)

    if args.validate:
        errors = validate(questions)
        for err in errors:
            print(err)
        print(f"{total} questões, {len(errors)} problema(s).")
        sys.exit(1 if errors else 0)

    if args.index:
        index, seed = args.index - 1, int(time.time())
    elif args.random:
        scheduled, _ = pick_index(total)
        index = random.choice([i for i in range(total) if i != scheduled])
        seed = int(time.time())
    else:
        index, seed = pick_index(total)

    poll = build_poll(questions[index], index, total, seed)

    if args.dry_run:
        print(poll["question"])
        for i, opt in enumerate(poll["options"]):
            mark = "  <- correta" if i == poll["correct"] else ""
            print(f"  {'ABCDEFGHIJ'[i]}) {opt}{mark}")
        print(f"Explicação: {poll['explanation']}")
        return

    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    chat_id = os.environ.get("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        raise SystemExit("Defina TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID.")

    result = send_poll(token, chat_id, poll)
    if not result.get("ok"):
        raise SystemExit(f"Falha ao enviar: {result}")
    print(f"Questão #{index + 1} enviada.")


if __name__ == "__main__":
    main()
