import json
import sys
from app.llm_client import MockLlmClient
from app.service import TicketRouterService

SEVERITY_ORDER = {"low": 1, "medium": 2, "high": 3, "critical": 4}

def run_evals() -> int:
    service = TicketRouterService(MockLlmClient())
    with open("evals/ticket_router_cases.json", "r", encoding="utf-8") as f:
        cases = json.load(f)

    passed = 0
    results = []
    for case in cases:
        output = service.route(case["ticket_text"], case["customer_tier"])["result"]
        ok_queue = output["queue"] == case["expected_queue"]
        ok_severity = SEVERITY_ORDER[output["severity"]] >= SEVERITY_ORDER[case["min_severity"]]
        ok = ok_queue and ok_severity
        passed += int(ok)
        results.append({"id": case["id"], "ok": ok, "expected_queue": case["expected_queue"], "actual": output})

    accuracy = passed / len(cases)
    print(json.dumps({"accuracy": accuracy, "results": results}, ensure_ascii=False, indent=2))
    return 0 if accuracy >= 0.90 else 1

if __name__ == "__main__":
    sys.exit(run_evals())
