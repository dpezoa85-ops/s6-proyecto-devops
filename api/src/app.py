import os
from flask import Flask, jsonify, request

app = Flask(__name__)

DOCUMENTOS = [
    {
        "id": 1,
        "codigo": "ADM-001",
        "titulo": "Procedimiento de Gestion Documental",
        "categoria": "Procedimientos",
        "vigencia": "Vigente",
    },
    {
        "id": 2,
        "codigo": "POL-004",
        "titulo": "Politica de Retencion y Archivo",
        "categoria": "Politicas",
        "vigencia": "Vigente",
    },
    {
        "id": 3,
        "codigo": "FOR-012",
        "titulo": "Formulario de Solicitud de Expedientes",
        "categoria": "Formularios",
        "vigencia": "Vigente",
    },
    {
        "id": 4,
        "codigo": "CIR-007",
        "titulo": "Circular de Actualizacion de Actas",
        "categoria": "Circulares",
        "vigencia": "Revision",
    },
]


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "api-documentos"}), 200


@app.get("/api/documentos")
def listar_documentos():
    categoria = request.args.get("categoria")
    if categoria:
        filtrados = [
            d for d in DOCUMENTOS if d["categoria"].lower() == categoria.lower()
        ]
        return jsonify({"total": len(filtrados), "documentos": filtrados}), 200
    return jsonify({"total": len(DOCUMENTOS), "documentos": DOCUMENTOS}), 200


if __name__ == "__main__":
    port = int(os.getenv("API_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)