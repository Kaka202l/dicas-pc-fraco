#!/usr/bin/env python3
"""Robô diário de dicas — roda no GitHub Actions, zero peso no notebook.

Escolhe a dica do dia (rodízio por dia do ano), salva em posts/AAAA-MM-DD.md
e, se TELEGRAM_BOT_TOKEN/TELEGRAM_CHAT_ID existirem no ambiente (Secrets),
envia pro Telegram. Stdlib apenas — nenhum custo de dependência.
"""
import datetime
import json
import os
import urllib.request

HOJE = datetime.date.today()
BASE = os.path.dirname(os.path.realpath(__file__))


def main():
    dicas = [l.strip() for l in open(os.path.join(BASE, "dicas.txt"), encoding="utf-8")
             if l.strip() and not l.startswith("#")]
    if not dicas:
        print("nenhuma dica em dicas.txt")
        return
    indice = HOJE.timetuple().tm_yday % len(dicas)
    dica = dicas[indice]
    texto = f"💡 Dica de PC fraco #{indice + 1} ({HOJE.isoformat()})\n\n{dica}"

    posts_dir = os.path.join(BASE, "posts")
    os.makedirs(posts_dir, exist_ok=True)
    caminho = os.path.join(posts_dir, f"{HOJE.isoformat()}.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(texto + "\n")

    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    if token and chat:
        payload = json.dumps({"chat_id": chat, "text": texto}).encode()
        req = urllib.request.Request(
            f"https://api.telegram.org/bot{token}/sendMessage",
            data=payload, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                print("Telegram:", resp.status)
        except Exception as e:  # nunca derruba o robô por causa do envio
            print("Telegram falhou (segue o dia):", e)
    print(texto)


if __name__ == "__main__":
    main()
