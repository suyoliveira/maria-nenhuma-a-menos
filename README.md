# Maria – Nenhuma a menos

Aplicação web em **Flask** com botão de pânico (**SOS**) voltada para a região do **Cariri (CE)**, que captura a localização (com fallback para Juazeiro do Norte), envia alerta automático no **Telegram**, gera links de **WhatsApp** e guarda o registo em `alertas.log`.

## Como rodar

```bash
pip install -r requirements.txt
export TELEGRAM_TOKEN="seu_token"
export TELEGRAM_CHAT_ID="seu_chat_id"
export CONTATOS_SOS="88999999999,88988888888"
python app.py
Variáveis de ambiente
TELEGRAM_TOKEN: token do bot do Telegram.

TELEGRAM_CHAT_ID: ID do chat que recebe os alertas.

CONTATOS_SOS: telefones separados por vírgula.

Rotas
GET /: carrega a página inicial.

POST /api/panico: dispara o alerta, regista em alertas.log e devolve os links do WhatsApp.
