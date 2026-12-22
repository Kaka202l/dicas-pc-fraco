# Subir pro GitHub (só você, logado na SUA conta — 5 min)

Pré-requisito: conta no github.com.

1. Crie um repositório novo chamado `dicas-pc-fraco` (público, sem README).
2. No terminal, dentro desta pasta (`automacao-diaria/`), rode:

```bash
git init
git add .
git commit -m "robô de dicas diárias"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/dicas-pc-fraco.git
git push -u origin main
```

3. Teste: no GitHub, aba **Actions** → "Dica diária automática" →
   **Run workflow**. Em ~1 min nasce o post do dia em `posts/`.
4. (Opcional) Token do Telegram: crie o bot com o @BotFather, pegue o
   token e o chat_id, e cadastre em Settings → Secrets and variables →
   Actions (nomes: TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID).
   **Não cole o token em chat/arquivo** — só lá nos Secrets, que só você vê.
