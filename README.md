# Quiz AWS Cloud Practitioner no Telegram

Envia uma questão da certificação **AWS Certified Cloud Practitioner (CLF-C02)** a cada 20 minutos, 24h por dia, como quiz do Telegram. Você toca na alternativa e o Telegram mostra na hora se acertou, junto com a explicação resumida.

- 318 questões originais nos 4 domínios (inclui questões "Escolha 2") da prova (Conceitos de Nuvem, Segurança, Tecnologia, Cobrança)
- As questões são embaralhadas a cada ciclo: todas aparecem antes de repetir
- A ordem das alternativas muda a cada envio, para você não decorar a posição
- Roda de graça no GitHub Actions, com o PC desligado

## Configuração (uns 10 minutos)

### 1. Criar o bot no Telegram
1. No Telegram, abra o **@BotFather** e envie `/newbot`.
2. Escolha um nome e um usuário (precisa terminar em `bot`).
3. Copie o **token** que ele te mandar (algo como `123456:ABC-...`). Não compartilhe esse token.
4. Abra o seu bot novo e envie um `oi` para ele.

### 2. Descobrir o seu chat_id
Nesta pasta, rode:
```powershell
python get_chat_id.py SEU_TOKEN
```
Anote o número que aparecer em `chat_id`.

### 3. Testar localmente (opcional)
```powershell
$env:TELEGRAM_BOT_TOKEN="SEU_TOKEN"; $env:TELEGRAM_CHAT_ID="SEU_CHAT_ID"; python send_question.py
```

### 4. Colocar no GitHub
1. Crie um repositório **público** em https://github.com/new (ex.: `aws-quiz-telegram`), sem README.
   Público porque, no plano grátis, repositórios públicos têm minutos de Actions ilimitados; um privado estouraria o limite de 2.000 min/mês com 72 execuções por dia. O token fica protegido nos Secrets, não no código.
2. Nesta pasta:
   ```powershell
   git init; git add .; git commit -m "Quiz AWS no Telegram"; git branch -M main
   ```
   ```powershell
   git remote add origin https://github.com/SEU_USUARIO/aws-quiz-telegram.git; git push -u origin main
   ```
3. No repositório: **Settings → Secrets and variables → Actions → New repository secret**. Crie:
   - `TELEGRAM_BOT_TOKEN` = seu token
   - `TELEGRAM_CHAT_ID` = seu chat_id
4. Na aba **Actions**, abra "Enviar questao AWS" e clique em **Run workflow** para testar. Depois disso ele roda sozinho a cada 20 minutos.

## Comandos úteis
| Comando | O que faz |
|---|---|
| `python send_question.py --dry-run` | Mostra a questão da vez sem enviar |
| `python send_question.py --index 10` | Envia a questão nº 10 |
| `python send_question.py --validate` | Confere se o banco respeita os limites do Telegram |

## Adicionar questões
Edite `questions.json`. Cada questão tem:
```json
{"d": "Segurança", "q": "Pergunta?", "o": ["Correta", "Errada 1", "Errada 2", "Errada 3"], "c": 0, "e": "Explicação curta"}
```
- `c` é a posição da alternativa correta (começa em 0). A ordem é embaralhada no envio.
- Limites do Telegram: pergunta até ~270 caracteres, alternativas até 100 e explicação até 200.
- Rode `--validate` antes de enviar para o GitHub.

## Observações
- **Pausar:** aba Actions → "Enviar questao AWS" → menu `...` → **Disable workflow**.
- O GitHub pode atrasar execuções agendadas em alguns minutos quando está sobrecarregado; isso é normal.
- O workflow `keepalive` faz um commit vazio por mês, porque o GitHub desativa agendamentos de repositórios sem atividade há 60 dias.
