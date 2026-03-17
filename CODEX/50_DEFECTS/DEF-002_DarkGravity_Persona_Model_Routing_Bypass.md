---
id: DEF-002
title: "DarkGravity: Swarm Persona Models Silently Fall Back to Hardcoded Defaults — Config YAML Never Loaded"
type: explanation
status: DRAFT
owner: architect
agents: [coder, tester]
tags: [darkgravity, defect, config, model-routing, silent-failure, P0]
related: [DEF-001, BLU-020]
created: 2026-03-17
updated: 2026-03-17
version: 1.0.0
---

> **BLUF:** The DarkGravity pipeline silently ignores the user's `config/darkgravity.yaml` model assignments for swarm personas. Premium models (GPT-5.4, Claude Opus 4.6, Claude Sonnet 4.6) defined in the config are never called. Instead, **every swarm persona uses hardcoded Gemini defaults** (`gemini-2.5-flash` / `gemini-3.1-pro`). The root cause is a relative path resolution bug in `settings.py` — the YAML config path resolves against the **project directory** (CWD), not `DARKGRAVITY_HOME`, so the config file is never found. No error or warning is emitted.

# DEF-002: Swarm Persona Models Silently Fall Back to Hardcoded Defaults

---

## 1. Severity

**P0 — Critical (Silent Configuration Bypass)**

This is the highest severity because:
- The user pays for premium API access (OpenRouter credits, Anthropic API keys) and explicitly configures premium models
- The system silently ignores their configuration and uses free Gemini defaults
- No error, warning, or log message indicates the config was not loaded
- The user has no way to detect this unless they parse audit trail JSONL manually
- All swarm personas run on the wrong models, compromising output quality

---

## 2. Environment

| Property | Value |
|:---------|:------|
| **Run ID** | `run-4ff7bd80` |
| **Date** | 2026-03-17T12:00:47Z |
| **Stage** | `researcher` |
| **DARKGRAVITY_HOME** | `/home/bdavidriggins/Documents/darkgravity` |
| **Config file (intended)** | `/home/bdavidriggins/Documents/darkgravity/config/darkgravity.yaml` |
| **Config file (resolved)** | `config/darkgravity.yaml` (relative to CWD) |
| **CWD at runtime** | `/home/bdavidriggins/Documents/agentic_architect` (project dir) |
| **Config exists at resolved path?** | ❌ **No** — `/home/bdavidriggins/Documents/agentic_architect/config/darkgravity.yaml` does not exist |

---

## 3. Expected vs Actual Models

### 3.1 What the User Configured (`config/darkgravity.yaml` — researcher section)

```yaml
researcher:
  model: "gemini-3.1-pro"
  swarm:
    enabled: true
    max_rounds: 3
    personas:
      draftsman:
        model: "openrouter/openai/gpt-5.4"
        fallback:
          - "openrouter/anthropic/claude-sonnet-4.6"
          - "openrouter/deepseek/deepseek-v3.2"
      cynic:
        model: "openrouter/anthropic/claude-opus-4.6"
        fallback:
          - "openrouter/moonshotai/kimi-k2.5"
          - "openrouter/deepseek/deepseek-v3.2"
      synthesizer:
        model: "openrouter/anthropic/claude-sonnet-4.6"
        fallback:
          - "openrouter/deepseek/deepseek-v3.2"
          - "gemini-3-flash"
      auditor:
        model: "gemini-3.1-pro"
        fallback:
          - "gemini-3-flash"
          - "openrouter/qwen/qwen3-coder:free"
```

### 3.2 What Actually Ran (from audit trail `run-4ff7bd80.transcript.jsonl`)

| # | Persona | Expected Model | Actual Model | Match |
|:--|:--------|:---------------|:-------------|:------|
| 1 | `researcher` (initial) | `gemini-3.1-pro` | `gemini-3.1-pro` | ✅ (default matches) |
| 2 | `swarm_draftsman` | `openrouter/openai/gpt-5.4` | `gemini-2.5-flash` | ❌ |
| 3 | `swarm_cynic_r1` | `openrouter/anthropic/claude-opus-4.6` | `gemini-3.1-pro` | ❌ |
| 4 | `swarm_synthesizer_r1` | `openrouter/anthropic/claude-sonnet-4.6` | `gemini-2.5-flash` | ❌ |
| 5 | `swarm_cynic_r2` | `openrouter/anthropic/claude-opus-4.6` | `gemini-3.1-pro` | ❌ |
| 6 | `swarm_auditor` | `gemini-3.1-pro` | `gemini-3.1-pro` | ✅ (default matches) |
| 7 | `swarm_repair_synth` | `openrouter/anthropic/claude-sonnet-4.6` | `gemini-2.5-flash` | ❌ |
| 8 | `swarm_re_auditor` | `gemini-3.1-pro` | `gemini-3.1-pro` | ✅ (default matches) |

**5 of 8 calls used the wrong model.** Only the calls where the configured model coincidentally matches the hardcoded default appear correct.

The actual models used (`gemini-2.5-flash` / `gemini-3.1-pro`) match the hardcoded defaults in `SwarmPersonaSettings` (settings.py lines 204-207) and `SwarmPersonaConfig` (swarming.py lines 199-202).

---

## 4. Root Cause Analysis

### 4.1 Primary Root Cause: YAML Path Resolution Failure

The pipeline script `run_pipeline.sh` (line 128-129) defaults `--config` to `config/darkgravity.yaml`:

```python
# bin/run_pipeline.sh, line 128-129
parser.add_argument("--config", default="config/darkgravity.yaml",
                    help="Config YAML path (default: config/darkgravity.yaml)")
```

This relative path is then set as an environment variable (line 145):

```python
# bin/run_pipeline.sh, line 145
os.environ["DG_CONFIG"] = args.config
```

In `settings.py`, the `load_yaml_and_migrate` validator resolves this path (lines 375-381):

```python
# settings.py, lines 375-381
yaml_path = Path(
    data.pop("_config_path", None)
    or os.environ.get("DG_CONFIG", "")
    or "config/darkgravity.yaml"
)
if yaml_path.exists():       # ← THIS CHECK FAILS
    ...
```

The `Path("config/darkgravity.yaml")` resolves **relative to CWD** — which is the project directory (`/home/bdavidriggins/Documents/agentic_architect/`), NOT `DARKGRAVITY_HOME` (`/home/bdavidriggins/Documents/darkgravity/`). Since the config file lives in the engine directory, not the project directory, the path check silently fails.

**The entire YAML config is never loaded.** All settings use Pydantic defaults.

### 4.2 Contributing Factor: Silent Failure — No Warning Emitted

When `yaml_path.exists()` returns `False`, the code simply skips the YAML loading block (line 380). There is no log message, no warning, no error. The user has zero visibility that their config was not loaded.

```python
# settings.py, lines 380-388 — NO WARNING BRANCH
if yaml_path.exists():
    try:
        with open(yaml_path) as f:
            yaml_data = yaml.safe_load(f) or {}
        for key, value in yaml_data.items():
            if key not in data or data[key] is None:
                data[key] = value
    except Exception:
        logger.debug("Suppressed exception in settings", exc_info=True)
# ← NO ELSE BRANCH: silent skip when config doesn't exist
```

### 4.3 Contributing Factor: Defaults Match One Config Profile

The hardcoded defaults in `SwarmPersonaSettings` (settings.py lines 204-207):

```python
class SwarmPersonaSettings(BaseSettings):
    draftsman: Any = "gemini-2.5-flash"     # ← hardcoded default
    cynic: Any = "gemini-3.1-pro"           # ← hardcoded default
    synthesizer: Any = "gemini-2.5-flash"   # ← hardcoded default
    auditor: Any = "gemini-3.1-pro"         # ← hardcoded default
```

These happen to match the `coder` stage config in the YAML, making it look like the coder config was loaded — but in reality, all agents are using the same defaults.

### 4.4 Full Failure Chain

```
1. bin/run_pipeline.sh sets DG_CONFIG="config/darkgravity.yaml" (relative)
    ↓
2. settings.py resolves Path("config/darkgravity.yaml") against CWD
    ↓
3. CWD = project dir (/home/.../agentic_architect/), not engine dir
    ↓
4. /home/.../agentic_architect/config/darkgravity.yaml does NOT exist
    ↓
5. yaml_path.exists() → False → YAML loading silently skipped
    ↓
6. All settings use Pydantic defaults (SwarmPersonaSettings defaults)
    ↓
7. draftsman="gemini-2.5-flash", cynic="gemini-3.1-pro" for EVERY agent
    ↓
8. Premium models (GPT-5.4, Claude Opus, Claude Sonnet) never called
    ↓
9. User pays API costs for default models, gets default-quality output
```

---

## 5. Impact Assessment

| Impact Area | Description |
|:------------|:-----------|
| **Financial** | User pays for OpenRouter API credits but premium models are never called |
| **Quality** | Swarm output quality limited to Gemini defaults instead of multi-model diversity (GPT-5.4 + Claude Opus + Claude Sonnet + Gemini) |
| **Trust** | Config file appears to work (no errors), but is silently ignored |
| **Debugging** | Only discoverable by parsing raw JSONL audit trail — no user-facing indication |
| **Scope** | Affects ALL pipeline invocations where `--config` is not an absolute path and CWD ≠ DARKGRAVITY_HOME |
| **Multi-model diversity** | The entire point of the swarm (adversarial debate across different model architectures) is defeated — all personas run on the same model family |

---

## 6. Steps to Reproduce

```bash
# 1. Navigate to a project directory (NOT the DarkGravity engine dir)
cd /home/bdavidriggins/Documents/agentic_architect

# 2. Run the pipeline WITHOUT an absolute --config path
DARKGRAVITY_HOME=/home/bdavidriggins/Documents/darkgravity
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Test request" \
  --project . \
  --stages researcher --json

# 3. Check the audit transcript for actual models used
grep -oP '"model"\s*:\s*"[^"]*"' .darkgravity/audit/run-*.transcript.jsonl

# Expected: openrouter/openai/gpt-5.4, openrouter/anthropic/claude-opus-4.6, etc.
# Actual:   gemini-2.5-flash, gemini-3.1-pro (hardcoded defaults — config never loaded)
```

---

## 7. Proposed Fixes

### 7.1 Fix 1: Resolve Config Path Relative to DARKGRAVITY_HOME (Critical)

The `--config` default path should resolve relative to the engine directory, not CWD.

**In `bin/run_pipeline.sh`:**

```python
# BEFORE (line 145):
os.environ["DG_CONFIG"] = args.config

# AFTER:
import os
config_path = args.config
if not os.path.isabs(config_path):
    # Resolve relative to DARKGRAVITY_HOME, not CWD
    engine_dir = os.environ.get("DARKGRAVITY_HOME", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    config_path = os.path.join(engine_dir, config_path)
os.environ["DG_CONFIG"] = config_path
```

### 7.2 Fix 2: Emit Warning When Config Not Found (Critical)

**In `settings.py` `load_yaml_and_migrate()`, add an else branch:**

```python
# BEFORE (line 380):
if yaml_path.exists():
    ...

# AFTER:
if yaml_path.exists():
    ...
else:
    import warnings
    logger.warning(
        "settings.config_not_found",
        path=str(yaml_path),
        resolved=str(yaml_path.resolve()),
        hint="Using hardcoded defaults. Pass --config with absolute path.",
    )
    # Also emit to stderr so it's visible even without structured logging
    import sys
    print(
        f"⚠️  WARNING: Config file not found: {yaml_path.resolve()}\n"
        f"   Using hardcoded defaults. Pass --config with an absolute path.\n",
        file=sys.stderr,
    )
```

### 7.3 Fix 3: Log Resolved Persona Models at Startup (Quick Win)

**In `swarming.py`, at the start of `SwarmExecutor.execute()`:**

```python
# After line 397: models = self.config.personas
logger.info(
    "swarm.models.resolved",
    agent=agent_name,
    draftsman=models.draftsman,
    cynic=models.cynic,
    synthesizer=models.synthesizer,
    auditor=models.auditor,
)
```

This provides immediate visibility into which models are being used, regardless of where they came from.

### 7.4 Fix 4: Add Config Assertion / Startup Diagnostic (Medium)

**Add a startup diagnostic check in `run_pipeline.sh`:**

```python
# After loading settings, verify config was loaded
settings = load_settings(config_path=args.config)

# Diagnostic: log which config was loaded
if hasattr(settings, '_config_loaded') and not settings._config_loaded:
    print(f"⚠️  No config loaded — using all defaults", file=sys.stderr)
else:
    # Verify persona models are not all defaults
    for agent in ('researcher', 'architect', 'coder'):
        agent_cfg = getattr(settings, agent)
        personas = agent_cfg.swarm.personas
        if all(getattr(personas, p, None) == default 
               for p, default in [
                   ('draftsman', 'gemini-2.5-flash'),
                   ('cynic', 'gemini-3.1-pro'),
               ]):
            logger.warning(
                "swarm.personas.all_defaults",
                agent=agent,
                hint="Config may not have loaded correctly"
            )
```

### 7.5 Fix 5: Print Swarm Model Matrix in Pipeline Header (Quick Win)

**In the `header()` function of `run_pipeline.sh`:**

```python
def header(config_name, stages, project, settings=None):
    ...
    if settings:
        for stage in stages:
            agent_cfg = getattr(settings, stage, None)
            if agent_cfg and agent_cfg.swarm.enabled:
                personas = agent_cfg.swarm.personas
                print(f"  {DIM}Swarm [{stage}]:{RESET}")
                print(f"    Draftsman:   {personas.get_model('draftsman')}")
                print(f"    Cynic:       {personas.get_model('cynic')}")
                print(f"    Synthesizer: {personas.get_model('synthesizer')}")
                print(f"    Auditor:     {personas.get_model('auditor')}")
```

This makes the actual models visible in the terminal at startup, so the user can immediately see if the wrong models are loaded.

---

## 8. Fix Priority

| Priority | Fix | Effort | Impact |
|:---------|:----|:-------|:-------|
| **P0** | §7.1 Resolve config path relative to DARKGRAVITY_HOME | Low (5 lines) | **Eliminates root cause** |
| **P0** | §7.2 Emit warning when config not found | Low (10 lines) | Prevents silent failure |
| **P1** | §7.5 Print swarm model matrix in header | Low (10 lines) | User sees models at startup |
| **P1** | §7.3 Log resolved persona models at start | Low (5 lines) | Audit trail shows models |
| **P2** | §7.4 Startup diagnostic assertion | Medium (15 lines) | Defense in depth |

**Minimum viable fix: §7.1 + §7.2 together.**

---

## 9. Affected Source Files

| File | Location (relative to DARKGRAVITY_HOME) | Issue |
|:-----|:-----------------------------------------|:------|
| `bin/run_pipeline.sh` | Line 128-129, 145 | `--config` default is relative, not resolved to engine dir |
| `src/darkgravity/engine/settings.py` | Lines 375-388 | YAML path silently skipped when not found |
| `src/darkgravity/engine/settings.py` | Lines 204-207 | `SwarmPersonaSettings` defaults match coder config |
| `src/darkgravity/engine/swarming.py` | Lines 199-202 | `SwarmPersonaConfig` defaults are same Gemini models |
| `src/darkgravity/engine/swarming.py` | Lines 262-265 | `from_settings()` falls back to same defaults |

---

## 10. Test Plan

### 10.1 Reproduce the Bug

```bash
cd /tmp/test-project && mkdir -p .darkgravity
DARKGRAVITY_HOME=/home/bdavidriggins/Documents/darkgravity
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Simple test" --project . --stages researcher --json

# Verify: audit transcript shows gemini-2.5-flash / gemini-3.1-pro
# (bug confirmed if premium models not used)
```

### 10.2 Verify Fix

After applying §7.1 + §7.2:

```bash
cd /tmp/test-project
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Simple test" --project . --stages researcher --json

# Verify:
# - [ ] Config loaded from $DARKGRAVITY_HOME/config/darkgravity.yaml
# - [ ] No "config not found" warning emitted
# - [ ] Audit transcript shows openrouter/openai/gpt-5.4 for draftsman
# - [ ] Audit transcript shows openrouter/anthropic/claude-opus-4.6 for cynic
# - [ ] Audit transcript shows openrouter/anthropic/claude-sonnet-4.6 for synthesizer
```

### 10.3 Negative Test: Missing Config Warning

```bash
# Rename config to force failure
mv $DARKGRAVITY_HOME/config/darkgravity.yaml $DARKGRAVITY_HOME/config/darkgravity.yaml.bak
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Simple test" --project . --stages researcher --json

# Verify: stderr shows ⚠️ WARNING about missing config
mv $DARKGRAVITY_HOME/config/darkgravity.yaml.bak $DARKGRAVITY_HOME/config/darkgravity.yaml
```

### 10.4 Explicit --config Test

```bash
# Absolute path should always work
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --config "$DARKGRAVITY_HOME/config/darkgravity.yaml" \
  --request "Simple test" --project . --stages researcher --json

# Verify: premium models used
```

---

## 11. Forensic Evidence

### 11.1 Audit Trail Files (Run ID: `run-4ff7bd80`)

- **Audit JSONL:** `.darkgravity/audit/run-4ff7bd80.jsonl` (8 entries)
- **Transcript JSONL:** `.darkgravity/audit/run-4ff7bd80.transcript.jsonl` (7 entries)
- **Output file:** `.darkgravity/output/run-81d0304291d6/researcher.md` (24,047 chars)

### 11.2 Model Evidence from Transcript

```
swarm_draftsman       → gemini-2.5-flash   (expected: openrouter/openai/gpt-5.4)
swarm_cynic_r1        → gemini-3.1-pro     (expected: openrouter/anthropic/claude-opus-4.6)
swarm_synthesizer_r1  → gemini-2.5-flash   (expected: openrouter/anthropic/claude-sonnet-4.6)
swarm_cynic_r2        → gemini-3.1-pro     (expected: openrouter/anthropic/claude-opus-4.6)
swarm_auditor         → gemini-3.1-pro     (expected: gemini-3.1-pro ✅)
swarm_repair_synth    → gemini-2.5-flash   (expected: openrouter/anthropic/claude-sonnet-4.6)
swarm_re_auditor      → gemini-3.1-pro     (expected: gemini-3.1-pro ✅)
```

### 11.3 Config File Path Verification

```bash
$ ls /home/bdavidriggins/Documents/agentic_architect/config/darkgravity.yaml
# ls: cannot access: No such file or directory

$ ls /home/bdavidriggins/Documents/darkgravity/config/darkgravity.yaml
# EXISTS — this is the correct location
```

---

## 12. Related Defects

- **DEF-001** (DarkGravity Whitespace Padding Truncation): May have been exacerbated by using Gemini defaults instead of the intended premium models, which may have better markdown table formatting.
