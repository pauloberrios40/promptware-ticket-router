import json
import time
from jsonschema import validate
from app.prompt_registry import PromptRegistry
from app.policy import validate_input

ALLOWED_QUEUES = ["billing", "identity", "payments", "infra", "other"]

class TicketRouterService:
    def __init__(self, llm_client, prompt_path="support/ticket_router.v1.yaml"):
        self.registry = PromptRegistry()
        self.prompt = self.registry.load(prompt_path)
        self.llm = llm_client

    def route(self, ticket_text: str, customer_tier: str = "standard") -> dict:
        validate_input(ticket_text)
        start = time.time()
        messages = self.registry.render_messages(
            self.prompt,
            ticket_text=ticket_text,
            customer_tier=customer_tier,
            allowed_queues=json.dumps(ALLOWED_QUEUES, ensure_ascii=False)
        )
        result = self.llm.complete_json(
            model=self.prompt["model"],
            temperature=self.prompt["temperature"],
            messages=messages
        )
        validate(instance=result, schema=self.prompt["output_schema"])
        elapsed_ms = round((time.time() - start) * 1000, 2)
        return {
            "prompt": f"{self.prompt['name']}@{self.prompt['version']}",
            "model": self.prompt["model"],
            "latency_ms": elapsed_ms,
            "result": result
        }
