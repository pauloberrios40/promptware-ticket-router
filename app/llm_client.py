import json
import os
from typing import Protocol

class LlmClient(Protocol):
    def complete_json(self, model: str, temperature: float, messages: list[dict]) -> dict:
        ...

class MockLlmClient:
    """Cliente determinístico para pruebas locales y CI. No requiere API key."""
    def complete_json(self, model: str, temperature: float, messages: list[dict]) -> dict:
        text = messages[-1]["content"].lower()
        if any(w in text for w in ["cobro", "tarjeta", "pago", "duplicó"]):
            return {"queue": "payments", "severity": "high", "rationale": "El ticket menciona pago/cobro con tarjeta."}
        if any(w in text for w in ["contraseña", "recuperación", "login", "sso"]):
            return {"queue": "identity", "severity": "medium", "rationale": "El problema corresponde a autenticación o identidad."}
        if any(w in text for w in ["timeout", "504", "producción", "api"]):
            return {"queue": "infra", "severity": "critical", "rationale": "Hay indisponibilidad o degradación técnica en producción."}
        if any(w in text for w in ["facturación", "invoice", "boleta", "factura"]):
            return {"queue": "billing", "severity": "low", "rationale": "El ticket trata sobre documentos o datos de facturación."}
        return {"queue": "other", "severity": "low", "rationale": "No hay evidencia suficiente para clasificar."}

class OpenAiLlmClient:
    """Adaptador opcional para usar un proveedor real. Requiere OPENAI_API_KEY."""
    def __init__(self):
        from openai import OpenAI
        self.client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

    def complete_json(self, model: str, temperature: float, messages: list[dict]) -> dict:
        response = self.client.chat.completions.create(
            model=model,
            temperature=temperature,
            messages=messages,
            response_format={"type": "json_object"},
        )
        return json.loads(response.choices[0].message.content)
