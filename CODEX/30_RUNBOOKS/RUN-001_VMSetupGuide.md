---
id: RUN-001
title: "VM Setup Guide — Ubuntu Cloud VM + Tailscale + NoMachine"
type: how-to
status: APPROVED
owner: architect
agents: [all]
tags: [infrastructure, vm, tailscale, nomachine, setup, training]
related: [BLU-001, RUN-002]
created: 2026-03-06
updated: 2026-03-06
version: 1.0.0
---

> **BLUF:** Step-by-step guide for training students to create an Ubuntu cloud VM (GCP primary, AWS/Azure alternatives), install Tailscale for mesh networking, and install NoMachine for remote desktop access. By the end, students can connect from their laptop to a full Linux desktop on their VM.

# VM Setup Guide

## Prerequisites

- [ ] Cloud account with VM creation permissions (GCP, AWS, or Azure)
- [ ] Credit card or billing account attached to cloud console
- [ ] Laptop with internet access and a terminal (any OS)
- [ ] Google One Ultra subscription activated

---

## Part 1: Create the Ubuntu VM

### Option A: Google Cloud Platform (Recommended)

#### 1. Open Google Cloud Console

Navigate to [console.cloud.google.com](https://console.cloud.google.com). Create a project if you don't have one.

#### 2. Enable the Compute Engine API

```bash
# Or via CLI (if gcloud is installed):
gcloud services enable compute.googleapis.com
```

#### 3. Create the VM

```bash
gcloud compute instances create agentic-dev-01 \
    --project=YOUR_PROJECT_ID \
    --zone=us-central1-a \
    --machine-type=c3d-standard-16 \
    --provisioning-model=SPOT \
    --image-family=ubuntu-2404-lts-amd64 \
    --image-project=ubuntu-os-cloud \
    --boot-disk-size=100GB \
    --boot-disk-type=pd-ssd \
    --tags=agentic-dev
```

**Or via Console UI:**
1. Compute Engine → VM Instances → **Create Instance**
2. Name: `agentic-dev-01`
3. Region: `us-central1`, Zone: `us-central1-a`
4. Machine type: `c3d-standard-16` (16 vCPU, 64 GB RAM)
5. Provisioning model: **Spot** (~$0.11/hr — significant savings)
6. Boot disk: Ubuntu 24.04 LTS, 100 GB SSD
7. Click **Create**

#### 4. SSH into the VM

```bash
gcloud compute ssh agentic-dev-01 --zone=us-central1-a
```

---

### Option B: Amazon Web Services (AWS)

#### 1. Launch an EC2 Instance

1. EC2 → **Launch Instance**
2. Name: `agentic-dev-01`
3. AMI: Ubuntu 24.04 LTS
4. Instance type: `m6i.4xlarge` (16 vCPU, 64 GB RAM) or similar
5. Key pair: Create or select existing
6. Storage: 100 GB gp3
7. **Request Spot Instance** under Advanced for cost savings
8. Security group: Allow SSH (port 22) and NX (port 4000)

#### 2. SSH into the VM

```bash
ssh -i your-key.pem ubuntu@YOUR_EC2_PUBLIC_IP
```

---

### Option C: Microsoft Azure

#### 1. Create a VM

1. Virtual Machines → **Create**
2. Name: `agentic-dev-01`
3. Image: Ubuntu Server 24.04 LTS
4. Size: `Standard_D16s_v5` (16 vCPU, 64 GB RAM)
5. Authentication: SSH public key
6. OS Disk: 100 GB Premium SSD
7. Check **Azure Spot Instance** for savings

#### 2. SSH into the VM

```bash
ssh -i your-key.pem azureuser@YOUR_VM_PUBLIC_IP
```

---

## Part 2: Initial VM Setup

Once SSH'd into any VM, run these commands:

### 1. Update the System

```bash
sudo apt update && sudo apt upgrade -y
```

### 2. Install Desktop Environment

NoMachine requires a desktop environment. Install a lightweight one:

```bash
# Install XFCE (lightweight, fast over remote)
sudo apt install -y xfce4 xfce4-goodies

# Set XFCE as default session
echo "xfce4-session" > ~/.xsession
```

### 3. Set a User Password

NoMachine requires a password for authentication:

```bash
sudo passwd $(whoami)
# Enter and confirm a strong password
```

---

## Part 3: Install Tailscale

Tailscale creates a secure mesh VPN between your laptop and VM — no port forwarding needed.

### 1. Install on the VM

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

### 2. Authenticate the VM

```bash
sudo tailscale up
```

This prints a URL. Open it in your browser, log in with your Tailscale account, and authorize the device.

### 3. Install on Your Laptop

- **macOS:** `brew install tailscale` or download from [tailscale.com/download](https://tailscale.com/download)
- **Windows:** Download from [tailscale.com/download](https://tailscale.com/download)
- **Linux:** Same `curl` command as above

### 4. Verify Connectivity

From your laptop:

```bash
# Find your VM's Tailscale IP
tailscale status

# Ping the VM via Tailscale
ping YOUR_VM_TAILSCALE_IP
```

You should see replies. The Tailscale IP (typically `100.x.x.x`) is now your private, secure route to the VM.

---

## Part 4: Install NoMachine

NoMachine provides a high-performance remote desktop — far better than VNC or RDP for development work.

### 1. Install on the VM

```bash
# Download NoMachine for Linux (amd64)
wget https://download.nomachine.com/download/8.16/Linux/nomachine_8.16.1_1_amd64.deb

# Install
sudo dpkg -i nomachine_8.16.1_1_amd64.deb

# Verify it's running
sudo /etc/NX/nxserver --status
```

> **Note:** Check [nomachine.com/download](https://www.nomachine.com/download) for the latest version URL.

### 2. Install on Your Laptop

Download the NoMachine **client** for your OS from [nomachine.com/download](https://www.nomachine.com/download).

### 3. Connect to the VM

1. Open NoMachine on your laptop
2. Click **New Connection**
3. Protocol: **NX**
4. Host: **Your VM's Tailscale IP** (e.g., `100.64.0.5`)
5. Port: **4000** (default)
6. Authentication: **Password**
7. Enter your VM username and the password you set earlier
8. Click **Connect**

You should see the XFCE desktop on your VM.

---

## Verification

Run these checks to confirm everything works:

```bash
# On your laptop — verify Tailscale mesh
tailscale status | grep agentic-dev

# On your laptop — verify NoMachine connection
# (You should see the VM desktop in the NoMachine window)

# On the VM — verify services
sudo /etc/NX/nxserver --status
tailscale status
```

**Expected result:** You can see and interact with your VM's Linux desktop through NoMachine, connected securely via Tailscale. No public ports exposed.

---

## Troubleshooting

| Symptom | Cause | Fix |
|:--------|:------|:----|
| Can't SSH to VM | Firewall blocking port 22 | Open port 22 in cloud security group/firewall |
| Tailscale `up` hangs | DNS resolution issue | Try `sudo tailscale up --accept-dns=false` |
| NoMachine shows black screen | No desktop environment | Verify XFCE installed: `dpkg -l | grep xfce4` |
| NoMachine "Authentication failed" | No password set | Run `sudo passwd $(whoami)` on VM |
| NoMachine laggy | Network latency | Choose VM region closest to your location |
| Can't reach Tailscale IP | Tailscale not running on laptop | Start Tailscale: `sudo tailscale up` |

---

## Checklist

- [ ] VM created and accessible via SSH
- [ ] Desktop environment (XFCE) installed
- [ ] User password set
- [ ] Tailscale installed on VM and laptop
- [ ] Tailscale mesh connectivity verified (ping works)
- [ ] NoMachine installed on VM and laptop
- [ ] NoMachine connection tested — can see VM desktop
- [ ] All commands are copy-paste ready

---

> **"Your laptop is a window. Your VM is the workshop."**
