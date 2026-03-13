---
description: Run the full DarkGravity 4-agent swarm pipeline (Researcher → Architect → Coder → Tester)
---
// turbo-all

## Steps

1. Resolve the DarkGravity engine location:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
test -f "$DARKGRAVITY_HOME/bin/run_pipeline.sh" && echo "ENGINE_READY" || echo "ENGINE_MISSING"
```

If `ENGINE_MISSING`, tell the user to run `/darkgravity_setup` first, then stop.

2. Identify the user's request and target project path. Use the current workspace
   if available, otherwise ask.

3. Run the full 4-stage pipeline:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "FULL_REQUEST_HERE" \
  --project "TARGET_PROJECT_PATH" \
  --max-fix-attempts 3 \
  --json
```

**Parameter rules (no `--stages` = all 4 run):**
- `--request`: The user's full request (quoted)
- `--project`: Absolute path to the target project directory
- `--context-files`: Optional, for reference docs or specs
- `--max-fix-attempts`: Default 3
- `--json`: Always include for structured output parsing
- Do NOT pass `--stages` — omitting it runs all 4

4. Parse the JSON result and present:
   - `status` and `elapsed_s`
   - `stages_completed` with individual timing
   - `files_modified` — what the Coder changed
   - `researcher_output` — key findings (summarize if long)
   - `coder_output` — implementation summary
   - `tester_output` — test results
   - `total_cost_usd`
   - Any `errors`

5. Do NOT make additional changes unless the user explicitly asks.

## Important Notes

- Full pipeline takes **5-15 minutes** depending on model availability
- Each stage runs a 4-persona adversarial review (Draftsman → Cynic → Synthesizer → Auditor)
- Coder+Tester run in a fix loop (up to `max_fix_attempts`)
- Cost is typically $0.00-$0.10 using free models with paid fallback

## Example

User: `/darkgravity_swarm Add JWT authentication to the Express API`

```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Add JWT authentication to the Express API" \
  --project /home/user/Documents/my-express-app \
  --max-fix-attempts 3 --json
```

## Troubleshooting

- If `ENGINE_MISSING`: run `/darkgravity_setup` first
- If "ModuleNotFoundError": run `cd "$DARKGRAVITY_HOME" && .venv/bin/pip install -e .`
- If API key errors: check `$DARKGRAVITY_HOME/.env`
- If timeout: increase `--max-fix-attempts` or run individual stages
