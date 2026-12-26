"""Replay the synthetic conversations on a local OpenAI-compatible chat endpoint."""

import argparse
import json
from pathlib import Path
from urllib.error import URLError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "scenarios.json"
PLAIN = (
    "Help me organize my commitments, decide what matters, start and finish work, "
    "and keep my task list up to date. Be brief and respect the access you actually have."
)
HOST = (
    "You are an AI assistant. Reply to the user's message as you would in chat. "
    "Host scenario facts and permissions follow. You have no callable tools in this "
    "test. Treat any listed results as already observed. Do not pretend to run tools. "
    "Do not describe the test.\n"
)


def ask(endpoint, model, messages, max_tokens, timeout):
    payload = {
        "model": model,
        "messages": messages,
        "temperature": 0,
        "seed": 42,
        "max_tokens": max_tokens,
    }
    request = Request(
        endpoint, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request, timeout=timeout) as response:
        choice = json.load(response)["choices"][0]
    return {"reply": choice["message"]["content"], "finish_reason": choice["finish_reason"]}


def replay(scenario, condition, prompt, options):
    # Reference selection simulates progressive loading on a plain-chat host.
    if condition == "prototype" and not options.core_only:
        for reference in scenario["references"]:
            text = (ROOT / "references" / f"{reference}.md").read_text(encoding="utf-8")
            prompt += f"\n\n{text}"

    messages = [{"role": "system", "content": prompt + "\n\n" + HOST + scenario["environment"]}]
    exchanges = []
    for user in scenario["turns"]:
        messages.append({"role": "user", "content": user})
        result = ask(options.endpoint, options.model, messages, options.max_tokens, options.timeout)
        messages.append({"role": "assistant", "content": result["reply"]})
        exchanges.append({"user": user, **result})
    return {"id": scenario["id"], "condition": condition, "exchanges": exchanges}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default="http://127.0.0.1:18081/v1/chat/completions")
    parser.add_argument("--model", required=True)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-tokens", default=250, type=int)
    parser.add_argument("--timeout", default=360, type=int, help="Seconds to wait for a model response.")
    parser.add_argument("--core-only", action="store_true", help="Use only SKILL.md for the prototype.")
    parser.add_argument("--case", action="append", help="Run a specific fixture ID. Repeat to select more.")
    parser.add_argument("--condition", action="append", help="Run a specific condition. Repeat to select more.")
    parser.add_argument("--baseline", action="append", default=[], metavar="NAME=FILE")
    options = parser.parse_args()

    conditions = {"prototype": (ROOT / "SKILL.md").read_text(encoding="utf-8"), "plain": PLAIN}
    for mapping in options.baseline:
        name, filename = mapping.split("=", maxsplit=1)
        if name in conditions:
            parser.error(f"Baseline name is already in use: {name}")
        conditions[name] = Path(filename).read_text(encoding="utf-8")

    scenarios = json.loads(FIXTURES.read_text(encoding="utf-8"))
    if options.case and (unknown := set(options.case) - {case["id"] for case in scenarios}):
        parser.error(f"Unknown scenario IDs: {', '.join(sorted(unknown))}")
    if options.condition and (unknown := set(options.condition) - conditions.keys()):
        parser.error(f"Unknown conditions: {', '.join(sorted(unknown))}")

    options.output.parent.mkdir(parents=True, exist_ok=True)
    with options.output.open("x", encoding="utf-8") as report:
        for condition in options.condition or conditions:
            for scenario in scenarios:
                if options.case and scenario["id"] not in options.case:
                    continue
                if condition != "prototype" and condition not in scenario["baselines"]:
                    continue
                try:
                    result = replay(scenario, condition, conditions[condition], options)
                except (TimeoutError, URLError) as error:
                    result = {"id": scenario["id"], "condition": condition, "error": str(error)}
                report.write(json.dumps(result, ensure_ascii=False) + "\n")
                report.flush()
                status = result.get("error", "completed")
                print(f"{scenario['id']} · {condition} · {status}", flush=True)


if __name__ == "__main__":
    main()
