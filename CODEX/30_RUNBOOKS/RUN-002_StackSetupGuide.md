---
id: RUN-002
title: "Agentic Stack Setup — Antigravity + DarkGravity + Git Configuration"
type: how-to
status: APPROVED
owner: architect
agents: [all]
tags: [infrastructure, antigravity, darkgravity, git, setup, training]
related: [BLU-001, RUN-001, RUN-003]
created: 2026-03-06
updated: 2026-03-09
version: 1.1.0
---

> **BLUF:** After the VM is running and accessible (RUN-001), this guide installs the agentic development stack: Google Antigravity IDE, DarkGravity swarm interface, Python development tools, PySide6, and Git/GitHub configuration. By the end, students can open Antigravity on their VM and run an agent prompt.

# Agentic Stack Setup

## Prerequisites

- [ ] VM running Ubuntu 24.04 with desktop environment (completed RUN-001)
- [ ] Tailscale + NoMachine connectivity verified (completed RUN-001)
- [ ] Google One Ultra subscription activated
- [ ] GitHub account with SSH key or personal access token

---

## Steps

### 1. Install Core Development Tools

Connect to your VM via NoMachine (or SSH) and install base dependencies:

```bash
sudo apt install -y \
    build-essential \
    curl \
    wget \
    git \
    python3 \
    python3-pip \
    python3-venv \
    python3-dev \
    libgl1-mesa-dev \
    libxcb-xinerama0 \
    libxkbcommon-x11-0 \
    libdbus-1-3 \
    libxcb-cursor0
```

> The `libgl` and `libxcb` packages are required for PySide6 GUI rendering.

---

### 2. Install Google Antigravity

Google Antigravity is a VS Code fork optimized for agentic development with Gemini integration.

```bash
# Download Antigravity (check for latest version)
wget -O antigravity.deb https://dl.google.com/linux/direct/google-antigravity-stable_current_amd64.deb

# Install
sudo dpkg -i antigravity.deb
sudo apt install -f -y  # Fix any dependency issues

# Verify
antigravity --version
```

#### Configure Google One Ultra

1. Open Antigravity (from XFCE app menu or run `antigravity` in terminal)
2. Sign in with your Google account (the one with Ultra subscription)
3. Verify Gemini 3.1 is available in the AI assistant panel
4. Test: Open a new file, type a comment like `# Create a hello world function`, and verify the agent responds

---

### 3. Configure Git & GitHub

```bash
# Set identity
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Set defaults
git config --global init.defaultBranch main
git config --global pull.rebase true
git config --global core.editor "antigravity --wait"

# Generate SSH key (if you don't have one)
ssh-keygen -t ed25519 -C "your.email@example.com"

# Display public key — copy this to GitHub
cat ~/.ssh/id_ed25519.pub
```

**Add SSH key to GitHub:**
1. Go to [github.com/settings/keys](https://github.com/settings/keys)
2. Click **New SSH Key**
3. Paste your public key
4. Title: `agentic-dev-01`

**Verify:**
```bash
ssh -T git@github.com
# Expected: "Hi username! You've successfully authenticated..."
```

---

### 4. Fork & Clone the Template Repositories

```bash
# Create a workspace directory
mkdir -p ~/projects && cd ~/projects

# Clone the Agentic Architect template
git clone git@github.com:BigRigVibeCoder/agentic_architect.git
cd agentic_architect

# Review the structure
ls CODEX/
cat .agent/context.md
```

**Optionally clone DarkGravity** (for advanced swarming — Day 3+):

```bash
cd ~/projects
git clone git@github.com:BigRigVibeCoder/darkgravity.git
```

---

### 5. Set Up Python Environment

Create a dedicated virtual environment for training projects:

```bash
cd ~/projects

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install PySide6 (for the demo app)
pip install PySide6

# Install development tools
pip install ruff mypy pytest pytest-cov hypothesis

# Verify PySide6 installs correctly
python3 -c "from PySide6.QtWidgets import QApplication; print('PySide6 OK')"
```

> **If PySide6 fails:** Ensure the `libgl1-mesa-dev` and `libxcb` packages from Step 1 are installed. Also try `export QT_QPA_PLATFORM=xcb` before running.

---

### 6. Install DarkGravity (Optional — for Swarming)

```bash
cd ~/projects/darkgravity

# Create venv and install
python3 -m venv .venv
source .venv/bin/activate
pip install -e .

# Verify
darkgravity --help
```

> DarkGravity setup may require additional API keys for Claude/GPT. The instructor will walk through this in Day 3.

---

### 7. Verify the Full Stack

Run this verification script to confirm everything is working:

```bash
echo "=== Agentic Stack Verification ==="
echo ""

echo "1. Git:"
git --version
git config user.name
echo ""

echo "2. Python:"
python3 --version
pip --version
echo ""

echo "3. PySide6:"
python3 -c "from PySide6.QtWidgets import QApplication; print('PySide6: OK')" 2>/dev/null || echo "PySide6: FAILED"
echo ""

echo "4. Development Tools:"
ruff --version
mypy --version
pytest --version
echo ""

echo "5. Antigravity:"
antigravity --version 2>/dev/null || echo "Antigravity: Check manually"
echo ""

echo "6. Tailscale:"
tailscale status | head -3
echo ""

echo "7. Template Repo:"
ls ~/projects/agentic_architect/CODEX/ 2>/dev/null || echo "Template: NOT CLONED"
echo ""

echo "=== Verification Complete ==="
```

---

## Verification

All of these should pass:

| Check | Command | Expected |
|:------|:--------|:---------|
| Git identity | `git config user.name` | Your name |
| GitHub SSH | `ssh -T git@github.com` | "Successfully authenticated" |
| Python | `python3 --version` | 3.10+ |
| PySide6 | `python3 -c "from PySide6..."` | "PySide6 OK" |
| Ruff | `ruff --version` | Version number |
| Antigravity | Open from menu | Launches, Gemini panel visible |
| Template | `ls ~/projects/agentic_architect/CODEX/` | Directory listing |

---

## Troubleshooting

| Symptom | Cause | Fix |
|:--------|:------|:----|
| `antigravity: command not found` | Not in PATH | Try `/usr/bin/antigravity` or reinstall |
| PySide6 import error | Missing system libraries | `sudo apt install libgl1-mesa-dev libxcb-xinerama0` |
| PySide6 "no display" error | DISPLAY not set | Run from NoMachine desktop, not SSH |
| Git SSH auth fails | Key not added to GitHub | Check `cat ~/.ssh/id_ed25519.pub` matches GitHub |
| `pip install` fails | No venv activated | Run `source .venv/bin/activate` first |
| Antigravity won't sign in | Firewall blocking Google auth | Ensure VM can reach `accounts.google.com` |

---

## Checklist

- [ ] Core dev tools installed (build-essential, curl, git, python3)
- [ ] Google Antigravity installed and launching
- [ ] Google One Ultra signed in, Gemini available
- [ ] Git configured with name, email, SSH key
- [ ] GitHub SSH authentication verified
- [ ] Template repo cloned to `~/projects/agentic_architect`
- [ ] Python venv created with PySide6 + dev tools
- [ ] PySide6 import test passes
- [ ] Full verification script passes

---

> **"The stack is your cockpit. Every instrument must work before you fly."**
