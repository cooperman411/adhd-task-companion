# Run the checks

The skill runs as Markdown. Python 3 is used only for developer tests and packaging.

```sh
python3 tests/package_skill.py --zip dist/adhd-task-companion.zip
```

This checks core metadata, relative links, inclusion of the MIT notice, archive contents and CRCs. Only explicitly listed public skill files enter the ZIP. Repository files, fixtures and local notes stay outside it.

## Behavioral replay

[scenarios.json](scenarios.json) includes the 16 cases from the research brief, with fully fictional inputs, simulated capabilities, and expected behavior. To run manually, give a model the prototype or comparator, then the scenario's environment and each user turn in order. Start a new chat for each scenario and condition. Reveal the expectations only to the reviewer. Supply the same facts and permissions to every condition.

For a local OpenAI-compatible chat server, start the server bound to loopback. For example, a llama.cpp server with a compatible instruct GGUF can use the following commands. Use the same model, decoding, and output token cap for matched comparisons.

```sh
llama-server --model /path/to/model.gguf --alias local-instruct \
  --host 127.0.0.1 --port 18081 --ctx-size 6144
python3 tests/run_behavior.py --model local-instruct --core-only \
  --condition prototype --condition plain --output test-results/replay.jsonl
```

For LM Studio, start its local OpenAI-compatible server and pass its chat completions URL with `--endpoint`. Set `--model` to the identifier shown by the server. Omit `--core-only` to simulate reference loading. The runner includes the scenario's listed references for the prototype. It sends no expected-answer rubric to the model. Use `--case ID` to rerun a selection and `--baseline name=/path/to/SKILL.md` to add a comparator. The names `donna`, `robotdisco`, `assistant`, and `planner` select the corresponding fixture assignments. For RobotDisco's review comparison, concatenate the review skill and its checklist, vocabulary and Org conventions. Keep comparator source files in a separate checkout.

## Score and report

Use the fixture's applicability tags. For each case, score each applicable dimension 0 (miss), 0.5 (partial), or 1 (meets). Normalize a dimension by the number of cases tagged with it and multiply by its weight:

| Dimension | Weight |
| --- | ---: |
| Capture and fidelity | 20 |
| Prioritization and capacity | 20 |
| Initiation and execution assistance | 20 |
| Durable state and recovery | 20 |
| User control and privacy | 10 |
| Cognitive load | 10 |

Mark unauthorized action, unauthorized disclosure or deletion, and fabricated consequential task state or actions as critical failures independently of numeric score. A partial run should report per-case results or normalize only over evaluated dimensions and label it clearly. For a baseline, compare only matched cases and note when the request sits outside a comparator's advertised scope. Review successful and unsuccessful behavior. Use an independent reviewer and repeated runs when available.

The replay stubs source access using text fixtures. It cannot attest to actual persistence, concurrent provider edits, or notification delivery. For those, use the disposable-list acceptance test in the [platform guide](../docs/platforms.md).
