---
description: Run DarkGravity architect stage to generate a task backlog from a spec
---
// turbo-all

## Steps

1. Resolve the DarkGravity engine location:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
test -f "$DARKGRAVITY_HOME/bin/run_pipeline.sh" && echo "ENGINE_READY" || echo "ENGINE_MISSING"
```

If `ENGINE_MISSING`, tell the user to run `/darkgravity_setup` first, then stop.

2. Identify the user's architecture request and target project path.

3. Run the architect stage:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "ARCHITECTURE_REQUEST_HERE" \
  --project "TARGET_PROJECT_PATH" \
  --stages architect \
  --json
```

**Parameter rules:**
- `--request`: The user's design/architecture request (quoted)
- `--project`: Absolute path to the target project directory
- `--stages architect`: Always just `architect` for this workflow
- `--context-files`: Optional, for reference specs or docs
- `--json`: Always include for structured output parsing

4. Present the architect's output — typically a structured task backlog
   with phases, file layouts, and implementation details.

5. Do NOT proceed to coder/tester unless the user explicitly asks.

## Example

User: `/darkgravity_architect Design a plugin system for the renderer`

```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Design a plugin system for the renderer" \
  --project /home/user/Documents/my-project \
  --stages architect --json
```

## Troubleshooting

- If `ENGINE_MISSING`: run `/darkgravity_setup` first
- If "ModuleNotFoundError": run `cd "$DARKGRAVITY_HOME" && .venv/bin/pip install -e .`
- If API key errors: check `$DARKGRAVITY_HOME/.env`
