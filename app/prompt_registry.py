from pathlib import Path
import yaml
from jinja2 import Template

class PromptRegistry:
    def __init__(self, base_path: str = "prompts"):
        self.base_path = Path(base_path)

    def load(self, relative_path: str) -> dict:
        path = self.base_path / relative_path
        if not path.exists():
            raise FileNotFoundError(f"Prompt no encontrado: {path}")
        with path.open("r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def render_messages(self, prompt: dict, **variables) -> list[dict]:
        missing = set(prompt.get("input_variables", [])) - set(variables.keys())
        if missing:
            raise ValueError(f"Variables faltantes para el prompt: {sorted(missing)}")

        messages = []
        for msg in prompt["messages"]:
            messages.append({
                "role": msg["role"],
                "content": Template(msg["content"]).render(**variables)
            })
        return messages
