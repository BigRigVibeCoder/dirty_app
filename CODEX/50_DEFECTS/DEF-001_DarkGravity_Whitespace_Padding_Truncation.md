---
id: DEF-001
title: "DarkGravity: LLM Whitespace Padding in Markdown Tables Truncates Researcher Output"
type: explanation
status: DRAFT
owner: architect
agents: [coder, tester]
tags: [darkgravity, defect, llm, output-formatting, data-loss]
related: [RUN-DG-001, BLU-020]
created: 2026-03-17
updated: 2026-03-17
version: 1.0.0
---

> **BLUF:** The DarkGravity researcher stage produces markdown tables where the LLM pads table cells with massive whitespace (60,000+ characters of spaces per row), consuming the entire output token budget and silently truncating the remaining research content. A 6-question research request returned only 1 of 6 sections — 94.6% of the output file was whitespace.

# DEF-001: LLM Whitespace Padding in Markdown Tables Truncates Researcher Output

---

## 1. Summary

When the DarkGravity researcher swarm produces a markdown comparison table as part of its output, the synthesizer model generates table rows with **extreme whitespace padding** — a single table cell can be padded to 60,000+ space characters. This consumes the model's output token budget, causing the response to be silently truncated mid-table. The remaining sections of the research are never generated.

**Severity:** P1 — High (silent data loss of research output)
**Component:** Researcher stage → Swarm output synthesis
**Root Cause:** LLM token-level whitespace generation in markdown table formatting

---

## 2. Environment

| Property | Value |
|:---------|:------|
| **Run ID** | `run-3ae70be3` |
| **Output Directory** | `.darkgravity/output/run-7aaffaad337f/` |
| **Audit Trail** | `.darkgravity/audit/run-3ae70be3.jsonl` |
| **Transcript** | `.darkgravity/audit/run-3ae70be3.transcript.jsonl` |
| **Date** | 2026-03-17T10:54:35Z – 2026-03-17T10:56:28Z |
| **Project** | `/home/bdavidriggins/Documents/agentic_architect` |
| **Stages** | `researcher` only |
| **Context Files** | `BLU-020_CODEX_System_Blueprint.md`, `GOV-005_AgenticDevelopmentLifecycle.md`, `.agent/context.md`, `MANIFEST.yaml` |

### 2.1 Swarm Persona Pipeline

| Persona | Model | Timestamp |
|:--------|:------|:----------|
| `swarm_draftsman` | `gemini-2.5-flash` | `2026-03-17T10:54:35.852673+00:00` |
| `swarm_cynic_r1` | `gemini-3.1-pro` | `2026-03-17T10:54:37.982137+00:00` |
| `swarm_auditor` | `gemini-3.1-pro` | `2026-03-17T10:55:43.973731+00:00` |
| `swarm_repair_synth` | `gemini-2.5-flash` | `2026-03-17T10:56:16.268660+00:00` |
| `swarm_re_auditor` | `gemini-3.1-pro` | `2026-03-17T10:56:28.807529+00:00` |

---

## 3. Steps to Reproduce

1. Run the DarkGravity researcher with a multi-part research request that is likely to produce comparison tables:

```bash
DARKGRAVITY_HOME="${DARKGRAVITY_HOME:-$HOME/.darkgravity-engine}"
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Compare framework A vs framework B vs framework C. Provide a tradeoff analysis table." \
  --project /path/to/project \
  --stages researcher \
  --output /path/to/output.md \
  --json
```

2. The researcher generates a markdown table with a column header like:
   ```
   Pure "Code-as-Guardrails" (e.g., NeMo Guardrails, Anthropic's internal critique)
   ```

3. The model pads subsequent table rows to match the header width, but instead of using a reasonable number of spaces, it generates **tens of thousands of space characters per cell**.

4. The output token budget is consumed by whitespace, and the response is truncated.

---

## 4. Forensic Evidence

### 4.1 Output File Analysis

**File:** `.darkgravity/output/run-7aaffaad337f/researcher.md`

| Metric | Value |
|:-------|:------|
| **Total file size** | 113,991 bytes |
| **Total lines** | 60 |
| **Lines 1–58 (actual content)** | ~6,100 bytes |
| **Line 59 (table row 1)** | **63,646 characters** |
| **Line 60 (table row 2)** | **44,236 characters** |
| **Whitespace in lines 59–60** | ~107,882 bytes (estimated) |
| **Whitespace percentage** | **94.6% of total output** |

### 4.2 Line-by-Line Character Counts

Normal content lines ranged from 0–683 characters. The two table rows were extreme outliers:

```
Line 1:      77 chars    ← "Here is the revised research brief..."
Line 8:     683 chars    ← Summary paragraph (longest normal line)
Line 47:    454 chars    ← NeMo Guardrails description
Line 57:     22 chars    ← "**Tradeoff Analysis:**"
Line 58:      0 chars    ← blank
Line 59: 63,646 chars    ← TABLE ROW (99.7% whitespace)  ← BUG
Line 60: 44,236 chars    ← TABLE ROW (99.6% whitespace)  ← BUG
                           ← FILE ENDS HERE (truncated)
```

### 4.3 Actual Content of Affected Lines

After whitespace cleanup (`sed 's/  \+/ /g'`):

**Line 59 (header row, cleaned):**
```
| Feature | Pure "Docs-as-Guardrails" (Current CODEX) | Pure "Code-as-Guardrails" (e.g., NeMo Guardrails, Anthropic's internal critique)
```

**Line 60 (data row, cleaned):**
```
| **Enforcement Strength** | Low (relies on agent adherence; no active prevention). | High (active runtime prevention and enforcement).
```

The actual semantic content of these two lines is **~340 characters**. The LLM generated **107,542 characters of pure whitespace** to pad them.

### 4.4 What Was Lost

The research request contained 6 questions. The output only covered Section 1 (Industry Comparison & Best Approach). The following sections were never generated:

| Section | Topic | Status |
|:--------|:------|:-------|
| §1 Industry Comparison | Framework comparison | ✅ Generated (partial — truncated mid-table) |
| §2 Missing Governance Docs | GOV-007 through GOV-011+ | ❌ **Lost** |
| §3 Compliance Workflows | New workflows needed | ❌ **Lost** |
| §4 Agent Control Mechanisms | Permissions, sandboxing, budgets | ❌ **Lost** |
| §5 Structural Optimization | CODEX area changes | ❌ **Lost** |
| §6 Industry Leader Comparison | Anthropic, Google, Microsoft practices | ❌ **Lost** |

---

## 5. Root Cause Analysis

### 5.1 Primary Cause: LLM Table Cell Padding

LLMs operating at the token level have no concept of "column width" in the same way a text editor does. When generating markdown tables, some models attempt to visually align columns by padding cells with space characters. This is normally harmless (a few extra spaces), but can degenerate into a **padding loop** where the model generates thousands of consecutive space tokens.

**Trigger conditions:**
- A table column header is unusually long (83+ characters in this case)
- The model tries to pad subsequent cells to match the header width
- Each space is a separate token, consuming output budget rapidly
- The model has no internal mechanism to detect that it's generating excessive whitespace

### 5.2 Contributing Factor: No Output Sanitization

DarkGravity currently writes the raw LLM output directly to the output file without any post-processing. There is no:
- Whitespace normalization pass
- Line length validation
- Token budget monitoring that detects degenerate output patterns
- Table formatting sanitization

### 5.3 Contributing Factor: Silent Truncation

When the output is truncated (either by token limit or by the LLM stopping mid-output), DarkGravity does not detect or report the truncation. The `--output` flag copies the truncated content to the destination file without warning.

---

## 6. Impact

| Impact Area | Description |
|:------------|:-----------|
| **Data Loss** | 5 of 6 research sections silently lost |
| **Cost** | Full API token cost incurred for a 16.7% complete output |
| **User Trust** | Output file exists and looks complete at first glance — user must manually verify |
| **Reproducibility** | Likely to recur whenever the LLM generates comparison tables with long headers |

---

## 7. Proposed Fixes

### 7.1 Fix 1: Output Sanitization (Quick Win)

**Add a post-processing step** to the output pipeline that normalizes whitespace before writing to the output file.

```python
# After receiving LLM output, before writing to file:
import re

def sanitize_output(text: str) -> str:
    """Collapse runs of 3+ spaces to a single space.
    
    Preserves intentional indentation (1-2 spaces) but eliminates
    the degenerate padding pattern (1000+ consecutive spaces).
    """
    # Collapse horizontal whitespace runs (3+ spaces → 1 space)
    text = re.sub(r' {3,}', ' ', text)
    return text
```

**Where to apply:** In the output writer that handles `--output` flag and the session file writer.

**Files likely affected:**
- Output stage handler (wherever `researcher.md` is written)
- The `--output` copy logic

### 7.2 Fix 2: Truncation Detection (Quick Win)

**Detect when LLM output appears truncated** and warn the user.

Heuristics for truncation detection:
- Output ends mid-table (unclosed `|` row without matching header/separator)
- Output ends mid-sentence (no terminal punctuation or markdown block closer)
- Output token count equals the model's max output token limit
- `finish_reason` from the API response is `length` rather than `stop`

```python
def detect_truncation(text: str, finish_reason: str) -> bool:
    """Detect if LLM output was truncated."""
    if finish_reason == "length":
        return True
    # Heuristic: ends mid-table
    lines = text.strip().split('\n')
    if lines and lines[-1].startswith('|') and not lines[-1].endswith('|'):
        return True
    return False
```

**User-facing warning:**
```
⚠️  WARNING: Researcher output appears truncated (finish_reason=length).
    Output may be incomplete. Consider splitting the request into smaller parts.
    Raw output saved to: .darkgravity/output/run-XXXX/researcher.md
```

### 7.3 Fix 3: Prompt-Level Table Formatting Instructions (Medium)

**Add explicit instructions to the researcher system prompt** to prevent degenerate table formatting:

```
FORMATTING RULES:
- When generating markdown tables, do NOT pad cells with spaces for visual alignment.
- Keep table cells compact. Each cell should contain only its content, no trailing whitespace.
- If a comparison requires more than 3 columns, use a vertical list format instead of a table.
- Never generate more than 2 consecutive space characters in any line.
```

**Where to apply:** The researcher persona's system prompt (likely in the prompt templates directory).

### 7.4 Fix 4: Output Budget Monitoring (Medium)

**Track token consumption during generation** and log warnings when degenerate patterns are detected.

```python
def monitor_output_health(tokens: list[str]) -> list[str]:
    """Monitor for degenerate output patterns during streaming."""
    warnings = []
    space_run = 0
    for token in tokens:
        if token.strip() == '':
            space_run += 1
            if space_run > 50:
                warnings.append(
                    f"Degenerate whitespace: {space_run} consecutive space tokens detected"
                )
        else:
            space_run = 0
    return warnings
```

### 7.5 Fix 5: Table Reformatting Post-Processor (Medium)

**Parse markdown tables in the output and reformat them** to eliminate excessive padding:

```python
def reformat_markdown_tables(text: str) -> str:
    """Find markdown tables and normalize column widths."""
    lines = text.split('\n')
    result = []
    in_table = False
    table_lines = []
    
    for line in lines:
        stripped = line.strip()
        if stripped.startswith('|'):
            in_table = True
            # Split cells, strip each, rejoin
            cells = [cell.strip() for cell in stripped.split('|')]
            normalized = '| ' + ' | '.join(c for c in cells if c) + ' |'
            table_lines.append(normalized)
        else:
            if in_table:
                result.extend(table_lines)
                table_lines = []
                in_table = False
            result.append(line)
    
    if table_lines:
        result.extend(table_lines)
    
    return '\n'.join(result)
```

### 7.6 Fix 6: Max Line Length Guard (Quick Win)

**Reject or truncate any individual line exceeding a configurable maximum** (e.g., 2000 characters):

```python
MAX_LINE_LENGTH = 2000

def enforce_line_limits(text: str) -> str:
    """Truncate any line exceeding MAX_LINE_LENGTH."""
    lines = text.split('\n')
    sanitized = []
    for i, line in enumerate(lines):
        if len(line) > MAX_LINE_LENGTH:
            logger.warning(
                f"Line {i+1} exceeds {MAX_LINE_LENGTH} chars ({len(line)} chars). "
                f"Truncating — likely degenerate whitespace padding."
            )
            line = re.sub(r' {3,}', ' ', line)  # Try cleanup first
            if len(line) > MAX_LINE_LENGTH:
                line = line[:MAX_LINE_LENGTH] + ' [TRUNCATED]'
        sanitized.append(line)
    return '\n'.join(sanitized)
```

---

## 8. Recommended Fix Priority

| Priority | Fix | Effort | Impact |
|:---------|:----|:-------|:-------|
| **1** | §7.1 Output Sanitization | Low (10 lines) | Eliminates the symptom |
| **2** | §7.2 Truncation Detection | Low (15 lines) | Warns user of data loss |
| **3** | §7.6 Max Line Length Guard | Low (10 lines) | Prevents degenerate lines |
| **4** | §7.3 Prompt-Level Instructions | Low (5 lines) | Reduces occurrence probability |
| **5** | §7.5 Table Reformatter | Medium (30 lines) | Clean table output |
| **6** | §7.4 Budget Monitoring | Medium (20 lines) | Runtime health monitoring |

**Recommended implementation order:** Fix 1 + Fix 2 + Fix 6 together as a single PR (minimal effort, maximum protection), then Fix 3 as a follow-up.

---

## 9. Test Plan

### 9.1 Reproduce the Bug

```bash
# Re-run the exact same request that triggered the bug
bash "$DARKGRAVITY_HOME/bin/run_pipeline.sh" \
  --request "Compare 3 AI governance frameworks in a detailed tradeoff table with long column headers" \
  --project /tmp/test-project \
  --stages researcher --json
```

Verify:
- [ ] Output file contains lines >1000 characters (bug present)
- [ ] Output file is truncated (bug present)

### 9.2 Verify Fix

After applying fixes:
- [ ] No line in output exceeds `MAX_LINE_LENGTH`
- [ ] Tables are properly formatted with compact cells
- [ ] All sections of a multi-part research request are present
- [ ] Truncation warning appears if output hits token limit
- [ ] `finish_reason` is logged in the audit trail

### 9.3 Regression Test

Create a test case that specifically generates comparison tables:
- [ ] 2-column table with short headers → should pass
- [ ] 3-column table with 80+ char headers → should pass (previously would trigger bug)
- [ ] 5-column table with very long headers → should pass

---

## 10. References

- **Affected output file:** `.darkgravity/output/run-7aaffaad337f/researcher.md`
- **Audit trail:** `.darkgravity/audit/run-3ae70be3.jsonl`
- **Transcript:** `.darkgravity/audit/run-3ae70be3.transcript.jsonl`
- **Research request context:** `CODEX/20_BLUEPRINTS/BLU-020_CODEX_System_Blueprint.md`
- **Cleaned output (post-sed):** `CODEX/70_RESEARCH/RES-010_AgentGovernance_SwarmResearch.md`
