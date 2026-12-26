# Test Instructions

The skill runs as Markdown. Use Python 3 to test and package it.

```sh
python3 tests/package_skill.py --zip dist/adhd-task-companion.zip
```

The script checks the skill metadata, relative links, MIT notice, file contents, and ZIP integrity. It packages only the named public skill files. It leaves test cases and private notes out of the ZIP.

## Run the Test Cases

The 16 cases contain fictional input, simulated access, and expected behavior. To run a case by hand, give the model the prompt, the case's environment, and each user message in order. Start a new chat for every case and prompt. Give each prompt the same facts and permissions. Share the expectations only with the reviewer. [Test Cases](scenarios.json)

For a local server with an OpenAI-compatible chat endpoint, bind the server to loopback. Here is an example with llama.cpp and a compatible instruct model in GGUF format. Use the same model, decoding settings, and output limit for each comparison.

```sh
llama-server --model /path/to/model.gguf --alias local-instruct \
  --host 127.0.0.1 --port 18081 --ctx-size 6144
python3 tests/run_behavior.py --model local-instruct --core-only \
  --condition prototype --condition plain --output test-results/replay.jsonl
```

For LM Studio, start the local server. Pass its chat completions URL with `--endpoint`. Set `--model` to the ID the server shows.

- To include the references named in the case, omit `--core-only`. The runner keeps the expected answers out of the model prompt.
- To run one case, use `--case ID`. To add a comparison prompt, use `--baseline name=/path/to/SKILL.md`. Use `donna`, `robotdisco`, `assistant`, or `planner` to match the options in the test cases.
- For the RobotDisco review test, join the review skill, checklist, vocabulary, and Org conventions in one text file. Keep comparison files in a separate checkout.

## Score and Report

For each dimension a case uses, score 0 for a miss, 0.5 for a partial result, or 1 when it meets the expectation. Add scores for that dimension and divide by the number of cases that use it. Multiply by the weight below.

| Dimension | Weight |
| --- | ---: |
| Capture and fidelity | 20 |
| Prioritization and capacity | 20 |
| Initiation and execution assistance | 20 |
| Durable state and recovery | 20 |
| User control and privacy | 10 |
| Cognitive load | 10 |

Record unauthorized actions, disclosures, deletions, and made-up changes with real consequences as critical failures. Report them separately from the score. For a partial run, show each case's result or score only the dimensions you tested and label the run as partial. Compare the same cases and say when a case asks for work outside a skill's scope. Record successes and misses. Use a separate reviewer and repeat runs when available.

These cases simulate access with text. Use a sample list to test real saves, concurrent changes, and notifications. [Platform Setup](../docs/platforms.md)
