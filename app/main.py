import argparse
import json
import os
from app.llm_client import MockLlmClient, OpenAiLlmClient
from app.service import TicketRouterService

def build_client(provider: str):
    if provider == "openai":
        return OpenAiLlmClient()
    return MockLlmClient()

def main():
    parser = argparse.ArgumentParser(description="Ejemplo de promptware engineering: ticket router")
    parser.add_argument("--ticket", required=True, help="Texto del ticket a clasificar")
    parser.add_argument("--tier", default="standard", help="standard | enterprise")
    parser.add_argument("--provider", default=os.getenv("LLM_PROVIDER", "mock"), choices=["mock", "openai"])
    args = parser.parse_args()

    service = TicketRouterService(build_client(args.provider))
    print(json.dumps(service.route(args.ticket, args.tier), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
