---
description: One-time bootstrap — clone DarkGravity engine, create venv, configure API keys
---
// turbo-all

## Prerequisites

- Python 3.11+ installed
- Git installed
- A Google AI Studio API key (free at https://aistudio.google.com/apikey)

## Steps

1. Check if DarkGravity is already installed:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
test -d "$DARKGRAVITY_HOME/src/darkgravity" && echo "ALREADY_INSTALLED" || echo "NOT_INSTALLED"
```

If `ALREADY_INSTALLED`, skip to step 5 (verify). Otherwise continue.

2. Clone the DarkGravity repository:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
git clone https://github.com/BigRigVibeCoder/darkgravity.git "$DARKGRAVITY_HOME"
```

3. Create the virtual environment and install dependencies:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
python3 -m venv "$DARKGRAVITY_HOME/.venv"
"$DARKGRAVITY_HOME/.venv/bin/pip" install --upgrade pip
"$DARKGRAVITY_HOME/.venv/bin/pip" install -e "$DARKGRAVITY_HOME"
```

4. **(Optional)** Install web search extras for the `--web-search` flag:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
"$DARKGRAVITY_HOME/.venv/bin/pip" install -e "$DARKGRAVITY_HOME[web]"
```

5. Configure API keys. Ask the user for their Google AI Studio API key, then write it:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
cat > "$DARKGRAVITY_HOME/.env" << 'EOF'
# DarkGravity API Keys
# Required: Google AI Studio (free tier)
DG_GOOGLE_AI_API_KEY=REPLACE_WITH_USER_KEY

# Optional: OpenRouter (paid fallback)
# DG_OPENROUTER_API_KEY=sk-or-v1-...
EOF
```

**IMPORTANT**: Replace `REPLACE_WITH_USER_KEY` with the actual key provided by the user.

6. Verify the installation:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
"$DARKGRAVITY_HOME/.venv/bin/python3" -c "from darkgravity.engine.pipeline import Pipeline; print('DarkGravity OK')"
```

Expected output: `DarkGravity OK`

7. Verify config files exist:
```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
ls -la "$DARKGRAVITY_HOME/config/darkgravity.yaml" "$DARKGRAVITY_HOME/config/darkgravity_cheap.yaml"
```

Both config profiles should be present:
- `darkgravity.yaml` — standard config (default)
- `darkgravity_cheap.yaml` — budget-friendly config for lower-cost runs

8. Report to the user:
   - Installation location: `$DARKGRAVITY_HOME`
   - Config profiles: `darkgravity.yaml` (standard), `darkgravity_cheap.yaml` (budget)
   - Web search: installed if step 4 was run, otherwise `--web-search` will not work
   - Available workflows: `/darkgravity_research`, `/darkgravity_architect`, `/darkgravity_coder`, `/darkgravity_swarm`
   - Remind them to set `DARKGRAVITY_HOME` in their shell profile if using a non-default location

## Troubleshooting

- If Python 3.11+ not found: install via `sudo apt install python3.11 python3.11-venv` or equivalent
- If clone fails (private repo): ensure SSH keys or token are configured for GitHub
- To reinstall: `rm -rf "$DARKGRAVITY_HOME"` and run this workflow again
- To use a custom location: `export DARKGRAVITY_HOME=/your/path` before running
- If `--web-search` fails later: re-run step 4 to install web extras
