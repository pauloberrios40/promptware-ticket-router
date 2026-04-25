# Promptware Ticket Router

Ejemplo mínimo de ingeniería de software aplicada a prompts.

El programa clasifica tickets de soporte usando un prompt versionado como artefacto de software. Incluye:

- Prompt externo al código en YAML.
- Versionado semántico del prompt.
- Renderizado de variables.
- Contrato de salida con JSON Schema.
- Política básica contra prompt injection.
- Cliente LLM mock para CI local.
- Adaptador opcional para OpenAI.
- Suite de evaluación offline.
- Pipeline de GitHub Actions.

## Estructura

```text
app/
  main.py              CLI del ejemplo
  service.py           Orquestación del caso de uso
  prompt_registry.py   Carga y renderizado de prompts
  policy.py            Validaciones de seguridad
  llm_client.py        Cliente mock y adaptador OpenAI
  evaluate.py          Evaluación offline
prompts/
  support/ticket_router.v1.yaml
evals/
  ticket_router_cases.json
tests/
  test_ticket_router.py
.github/workflows/
  promptware-ci.yml
```

## Ejecución local

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]

python -m app.main --ticket "El cobro se duplicó después de pagar con tarjeta" --tier enterprise
```

## Ejecutar pruebas y evaluación

```bash
pytest
python -m app.evaluate
```

## Usar OpenAI de forma opcional

```bash
export OPENAI_API_KEY="..."
python -m app.main --provider openai --ticket "No puedo cambiar mi contraseña"
```

## Qué demuestra

Este ejemplo muestra cómo un prompt deja de ser un string suelto dentro del código y pasa a ser un artefacto gobernable:

1. Se define en YAML con nombre, versión, dueño, riesgo, modelo, temperatura y contrato.
2. Se revisa por pull request en Git.
3. Se valida con tests unitarios y evaluaciones offline.
4. Se bloquean entradas inseguras antes de llamar al modelo.
5. Se registra qué versión de prompt y modelo generó cada salida.
6. Se puede revertir cambiando la versión del prompt.
