# 🐍 Python Demo

![Python](assets/python-logo.png)

A personal collection of Python projects, experiments, examples, and learning exercises.

This repository contains multiple independent Python projects organized into separate folders. New projects can be added as new folders without creating a separate Git repository.

---

## 📁 Repository Structure

```text
python-demo/
│
├── assets/
│   └── python-logo.png
│
├── qrcode/
│   └── QR code related Python project
│
├── webcam/
│   └── Webcam related Python project
│
├── mcp-server/
│   └── Future MCP server project
│
├── .gitignore
└── README.md
```

> The structure will grow as new Python projects are added.

---

## 🚀 Projects

### 🔳 qrcode

Python experiments and examples related to QR code generation and processing.

Location:

```text
qrcode/
```

---

### 📷 webcam

Python experiments and examples involving webcam access and image/video processing.

Location:

```text
webcam/
```

---

### 🤖 mcp-server

A future project for experimenting with MCP (Model Context Protocol) servers.

Location:

```text
mcp-server/
```

---

## ➕ Adding a New Project

New Python projects should normally be added as a new folder under this repository.

For example:

```text
python-demo/
├── qrcode/
├── webcam/
├── mcp-server/
├── fastapi-demo/
├── opencv-demo/
├── automation/
└── my-new-project/
```

After creating the new project, Git can track it automatically.

```bash
git status
git add .
git commit -m "Add my-new-project"
git push
```

There is no need to create another Git repository inside the new folder.

---

## 🐍 Python Environment

Each project can have its own Python virtual environment.

For example:

```bash
cd qrcode
python3 -m venv .venv
source .venv/bin/activate
```

Because `.venv/` is included in `.gitignore`, the virtual environment will not be uploaded to GitHub.

---

## 🔄 Typical Git Workflow

After making changes:

```bash
git status
git add .
git commit -m "Describe what changed"
git push
```

To see the current repository status:

```bash
git status
```

To see previous commits:

```bash
git log --oneline
```

---

## 📌 Important Rule

This repository uses **one Git repository at the parent level**:

```text
python-demo/
└── .git/
```

Individual projects such as `qrcode`, `webcam`, and `mcp-server` are folders inside that repository.

Avoid creating additional `.git` directories inside those project folders unless you intentionally want them to become separate repositories/submodules.

---

## 🎯 Purpose

This repository is intended as a growing Python playground for:

* Python fundamentals
* Automation
* QR codes
* Webcam and computer vision experiments
* APIs
* MCP servers
* AI/ML experiments
* Networking
* Useful Python utilities
* Learning projects
* Future experiments

---

## 📚 Project Organization

As the repository grows, each project can contain its own files:

```text
project-name/
├── README.md
├── requirements.txt
├── src/
├── tests/
└── ...
```

For very small experiments, a simpler structure is perfectly fine:

```text
project-name/
├── main.py
└── README.md
```

---

## 🛡️ Security

Never commit:

* Passwords
* API keys
* Access tokens
* Private keys
* `.env` files containing secrets
* Personal credentials

Use environment variables or a local `.env` file instead.

---

## 📜 License

Add a license here when you decide how you want others to use the projects in this repository.

---

**Python Demo — one repository, many Python projects. 🐍**

