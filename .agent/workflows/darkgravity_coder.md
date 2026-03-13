---
description: Run DarkGravity coder+tester stages to generate and test code
---
// turbo-all

## Steps

1. Resolve the DarkGravity engine location:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
test -f "$DARKGRAVITY_HOME/bin/run_pipeline.sh" && echo "ENGINE_READY" || echo "ENGINE_MISSING"
```

If `ENGINE_MISSING`, tell the user to run `/darkgravity_setup` first, then stop.

2. Identify the user's coding request and target project path.

3. Run the coder+tester stages:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "CODING_REQUEST_HERE" \
  --project "TARGET_PROJECT_PATH" \
  --stages coder tester \
  --max-fix-attempts 3 \
  --json
```

**Parameter rules:**
- `--request`: The user's coding request (quoted)
- `--project`: Absolute path to the target project directory
- `--stages coder tester`: Always both together (they run in a fix loop)
- `--max-fix-attempts`: Default 3, increase for complex tasks
- `--context-files`: Optional, for specs or reference code
- `--json`: Always include for structured output parsing

4. Parse the JSON result and present:
   - `files_modified` — what was created/changed
   - `coder_output` — implementation details
   - `tester_output` — test results and pass/fail
   - `elapsed_s` and cost summary

5. Do NOT proceed to additional stages unless the user explicitly asks.

## Important Notes

- Coder and Tester always run together in a fix loop
- The Coder writes code, the Tester runs tests, failed → Coder revises
- Loops up to `max_fix_attempts` times

## Example

User: `/darkgravity_coder Implement the login endpoint from the architect spec`

```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Implement the login endpoint from the architect spec" \
  --project /home/user/Documents/my-project \
  --stages coder tester --max-fix-attempts 3 --json
```

## Troubleshooting

- If `ENGINE_MISSING`: run `/darkgravity_setup` first
- If "ModuleNotFoundError": run `cd "$DARKGRAVITY_HOME" && .venv/bin/pip install -e .`
- If API key errors: check `$DARKGRAVITY_HOME/.env`
