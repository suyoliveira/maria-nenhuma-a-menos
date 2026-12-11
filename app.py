from flask import Flask, render_template, request, jsonify
from datetime import datetime
from urllib.parse import quote
from zoneinfo import ZoneInfo
import json
import os
import requests

app = Flask(__name__)
LOG_FILE = "alertas.log"

TELEGRAM_TOKEN = os.environ.get("TELEGRAM_TOKEN", "")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID", "")


def registrar_alerta(payload: dict) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(payload, ensure_ascii=False) + "\n")


def enviar_telegram(mensagem: str) -> bool:
    """Envia a mensagem automaticamente para o chat configurado no Telegram."""
    if (
        not TELEGRAM_TOKEN
        or not TELEGRAM_CHAT_ID
        or TELEGRAM_TOKEN == "COLE_SEU_TOKEN_AQUI"
        or TELEGRAM_CHAT_ID == "COLE_SEU_CHAT_ID_AQUI"
    ):
        return False

    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    payload = {
        "chat_id": TELEGRAM_CHAT_ID,
        "text": mensagem,
    }
    try:
        resp = requests.post(url, json=payload, timeout=8)
        return resp.status_code == 200
    except Exception:
        return False


@app.route("/")
def index():
    raw = os.environ.get("CONTATOS_SOS", "")
    contatos = [n.strip() for n in raw.split(",") if n.strip()]
    return render_template("index.html", contatos_sos=contatos)


@app.route("/api/panico", methods=["POST"])
def panico():
    dados    = request.get_json(silent=True) or {}
    lat      = dados.get("lat")
    lng      = dados.get("lng")
    contatos = dados.get("contatos", [])
    nome     = dados.get("nome", "Uma mulher")

    if lat is None or lng is None:
        return jsonify({"ok": False, "erro": "Localização não informada"}), 400

    fuso_br   = ZoneInfo("America/Fortaleza")
    agora     = datetime.now(fuso_br)
    link_maps = f"https://www.google.com/maps?q={lat},{lng}"
    horario   = agora.strftime("%d/%m/%Y às %H:%M")

    mensagem = (
        f"🚨 ALERTA MARIA 🚨\n\n"
        f"{nome} acionou o botão de pânico.\n"
        f"🕒 {horario}\n"
        f"📍 Localização: {link_maps}\n\n"
        f"Por favor, tente contato imediatamente. "
        f"Se não conseguir, acione a Polícia (190)."
    )

    enviado_telegram = enviar_telegram(mensagem)

    links = []
    for tel in contatos:
        tel_limpo = "".join(filter(str.isdigit, str(tel)))
        if not tel_limpo.startswith("55"):
            tel_limpo = "55" + tel_limpo
        links.append({
            "telefone": tel,
            "wa_link": f"https://wa.me/{tel_limpo}?text={quote(mensagem)}"
        })

    alerta = {
        "timestamp": agora.isoformat(),
        "nome": nome,
        "lat": lat,
        "lng": lng,
        "link_maps": link_maps,
        "mensagem": mensagem,
        "contatos": contatos,
        "enviado_telegram": enviado_telegram,
    }
    registrar_alerta(alerta)

    return jsonify({
        "ok": True,
        "mensagem": mensagem,
        "link_maps": link_maps,
        "links_whatsapp": links,
        "enviado_telegram": enviado_telegram,
        "total_contatos": len(contatos),
    })


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
