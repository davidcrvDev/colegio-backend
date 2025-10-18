# app/chatbot.py
import logging
import json
from fastapi import APIRouter
from pydantic import BaseModel
import pandas as pd
import requests

router = APIRouter()
logger = logging.getLogger("chatbot")
logger.setLevel(logging.INFO)

LMSTUDIO_URL = "http://localhost:1234/v1/chat/completions"
EXCEL_PATH = "datos_institucion.xlsx"  # o el nombre que generas al iniciar

# ------------------ Cargar Excel (una vez) ------------------
try:
    sheets = pd.read_excel(EXCEL_PATH, sheet_name=None)  # dict: {sheet_name: DataFrame}
    logger.info("Excel cargado: hojas = %s", list(sheets.keys()))
except Exception as e:
    logger.exception("No se pudo cargar el Excel: %s", e)
    sheets = {}

# Construir un "knowledge_base" compacto (JSON string) opcional
def build_kb_text():
    parts = []
    for sheet_name, df in sheets.items():
        if df is None or df.empty:
            continue
        # tomar primeras N filas si es muy grande
        for i, row in df.head(100).iterrows():
            # construir línea con columnas relevantes
            row_text = "; ".join([f"{col}: {row[col]}" for col in df.columns if pd.notna(row[col])])
            parts.append(f"[{sheet_name}] {row_text}")
    kb = "\n".join(parts)
    return kb

knowledge_base_text = build_kb_text()
logger.info("Knowledge base length: %d chars", len(knowledge_base_text))

# ------------------ Request model ------------------
class AskRequest(BaseModel):
    question: str

# ------------------ Helper: búsqueda por término simple ------------------
def search_excel(term: str, max_rows=10):
    term = term.lower().strip()
    results = []
    for sheet_name, df in sheets.items():
        if df is None or df.empty:
            continue
        # convertir todo a str y buscar term en filas
        mask = df.astype(str).apply(lambda col: col.str.lower().str.contains(term, na=False))
        rows_mask = mask.any(axis=1)
        if rows_mask.any():
            # limitar filas
            matched = df[rows_mask].head(max_rows).to_dict(orient="records")
            for r in matched:
                results.append({"sheet": sheet_name, "row": r})
    return results

# ------------------ Endpoint /ask ------------------
@router.post("/ask")
def ask(req: AskRequest):
    question = req.question
    logger.info("Received question: %s", question)

    # 1) Búsqueda local simple en Excel
    found = search_excel(question, max_rows=5)
    if found:
        # Formatear respuesta clara y retornar (sin llamar al modelo)
        answer_lines = []
        for f in found:
            row = f["row"]
            row_text = ", ".join([f"{k}: {v}" for k, v in row.items()])
            answer_lines.append(f"{f['sheet']} -> {row_text}")
        answer_text = "\n".join(answer_lines)
        logger.info("Found in Excel -> returning %d results", len(found))
        return {"answer": answer_text}

    # 2) Si no encontró nada, llamar a LM Studio pasando el knowledge_base como contexto
    # Construir prompt: incluir KB (si no es muy grande) y la pregunta
    system_prompt = (
        "Eres un asistente del Colegio Cambridge. Responde usando únicamente la información "
        "proporcionada a continuación. Si no encuentras la respuesta, di claramente que no está disponible.\n\n"
    )
    if knowledge_base_text and len(knowledge_base_text) < 200000:  # evita payloads enormes
        system_prompt += "Base de datos (resumen):\n" + knowledge_base_text + "\n\n"
    else:
        system_prompt += "Base de datos: (no disponible o muy grande para enviar completa)\n\n"

    payload = {
        "model": "liquid/lfm2-1.2b",  # ajusta al modelo que tengas en LM Studio
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        "temperature": 0.2,
        "max_tokens": 800
    }

    logger.info("Forwarding to LM Studio (size kb=%d chars)", len(knowledge_base_text))
    try:
        resp = requests.post(LMSTUDIO_URL, json=payload, timeout=30)
        resp.raise_for_status()
        j = resp.json()
        logger.debug("LMStudio response keys: %s", list(j.keys()))
        # Leer el contenido según la respuesta típica
        content = j["choices"][0]["message"]["content"]
        logger.info("LMStudio answered (len=%d)", len(content))
        return {"answer": content}
    except Exception as e:
        logger.exception("Error calling LM Studio: %s", e)
        return {"answer": f"Error al conectar con el modelo: {str(e)}"}
