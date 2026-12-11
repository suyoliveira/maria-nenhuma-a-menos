# Maria – Nenhuma a menos

Aplicação web feita com **Flask** e **HTML/CSS/JavaScript** com um botão de pânico (**SOS**) para situações de emergência. Ao ser acionado, o sistema obtém a localização da usuária (com fallback simulado para Juazeiro do Norte em caso de falha ou falta de permissão do GPS), envia um alerta automático pelo **Telegram Bot API**, gera links diretos para o **WhatsApp** (`wa.me`) e salva o registro em `alertas.log`.

## Funcionalidades

- **Botão de pânico (SOS):** Dispara o alerta com feedback visual em tempo real na tela.
- **Geolocalização no navegador:** Tenta capturar latitude e longitude via `navigator.geolocation.getCurrentPosition` (`enableHighAccuracy: true`, timeout de 8s); se não disponível ou bloqueada, usa coordenadas de fallback (`-7.2131, -39.3153` — Juazeiro do Norte).
- **Envio automático pelo Telegram:** Envia mensagem com data/hora no fuso de Fortaleza/Brasil (`America/Fortaleza`), nome da usuária e link do Google Maps para o `TELEGRAM_CHAT_ID` configurado.
- **Links rápidos para WhatsApp:** Gera URLs `https://wa.me/55...` com a mensagem codificada para cada número em `CONTATOS_SOS`.
- **Registro de alertas (`alertas.log`):** Grava cada disparo em formato JSON Lines com timestamp, coordenadas, mensagem, contatos e status do envio ao Telegram.
- **Atalhos de emergência:** Links diretos para ligação (**180** – Central de Atendimento à Mulher e **190** – Polícia Militar) e layout responsivo.

## Estrutura do projeto

```text
.
|-- app.py              # Aplicação Flask, integração Telegram, links WhatsApp e log
|-- requirements.txt    # Dependências Python do projeto
|-- .gitignore          # Arquivos ignorados pelo Git (ex.: alertas.log, __pycache__)
|-- static/
|   `-- MARIA.jpeg      # Ícone (apple-touch-icon) usado no HTML
`-- templates/
    `-- index.html      # Interface do botão SOS, geolocalização e chamadas à API
Variáveis de ambiente
Variável	Obrigatória	Descrição
TELEGRAM_TOKEN	Não*	Token do bot criado no @BotFather do Telegram.
TELEGRAM_CHAT_ID	Não*	ID do chat/grupo/canal que receberá os alertas automáticos.
CONTATOS_SOS	Não	Telefones separados por vírgula (ex.: 88999999999,88988888888).
*Se TELEGRAM_TOKEN ou TELEGRAM_CHAT_ID não estiverem configurados, o envio automático pelo Telegram não ocorre (enviado_telegram: false), mas o alerta continua sendo registrado e os links do WhatsApp são gerados normalmente.

Como executar localmente
1. Instale as dependências
Bash
pip install -r requirements.txt
2. Defina as variáveis de ambiente
Linux / macOS:

Bash
export TELEGRAM_TOKEN="seu_token_aqui"
export TELEGRAM_CHAT_ID="seu_chat_id_aqui"
export CONTATOS_SOS="88999999999,88988888888"
Windows (PowerShell):

PowerShell
$env:TELEGRAM_TOKEN="seu_token_aqui"
$env:TELEGRAM_CHAT_ID="seu_chat_id_aqui"
$env:CONTATOS_SOS="88999999999,88988888888"
3. Inicie o servidor
Bash
python app.py
Acesse em http://localhost:5000.

Endpoints
GET /: Renderiza templates/index.html com os contatos vindos de CONTATOS_SOS.

POST /api/panico: Recebe {"lat", "lng", "contatos", "nome"}, envia o alerta ao Telegram, registra em alertas.log e retorna os links do WhatsApp e o link do Google Maps.

Observações
HTTPS: Navegadores costumam exigir HTTPS para geolocalização fora de localhost.

Produção: Desative debug=True no app.py e use um servidor WSGI (como Gunicorn) ao publicar.

Dados sensíveis: Mantenha alertas.log no .gitignore para não subir registros com localizações reais.
