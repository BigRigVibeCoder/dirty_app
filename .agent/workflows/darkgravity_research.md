---
description: Run DarkGravity research swarm on a topic or attached documents
---
// turbo-all

## Steps

1. Resolve the DarkGravity engine location:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
test -f "$DARKGRAVITY_HOME/bin/run_pipeline.sh" && echo "ENGINE_READY" || echo "ENGINE_MISSING"
```

If `ENGINE_MISSING`, tell the user to run `/darkgravity_setup` first, then stop.

2. Identify the user's research topic from their message. Note any referenced documents.

3. If documents were referenced, note their absolute paths. If they're not in the
   project directory, copy them in first.

4. Run the research swarm via the CLI runner:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "RESEARCH_TOPIC_HERE" \
  --project "TARGET_PROJECT_PATH" \
  --stages researcher \
  --context-files path/to/doc1.md path/to/doc2.md \
  --json
```

**Parameter rules:**
- `--request`: The user's research topic (natural language, quoted)
- `--project`: Absolute path to the target project directory
- `--stages researcher`: Always just `researcher` for this workflow
- `--context-files`: Optional, relative paths from project root
- `--json`: Always include for structured output parsing

5. Parse the JSON result and present `researcher_output` in a well-formatted manner.
   Include `elapsed_s` and token counts as a summary footer.

6. Do NOT proceed to additional stages unless the user explicitly asks.

## Example

User: `/darkgravity_research quantum error correction breakthroughs 2026`

```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Research quantum error correction breakthroughs in 2026" \
  --project /home/user/Documents/my-project \
  --stages researcher --json
```

## Troubleshooting

- If `ENGINE_MISSING`: run `/darkgravity_setup` first
- If "ModuleNotFoundError": run `cd "$DARKGRAVITY_HOME" && .venv/bin/pip install -e .`
- If API key errors: check `$DARKGRAVITY_HOME/.env`
