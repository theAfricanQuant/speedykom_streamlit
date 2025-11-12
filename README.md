# 🚀 Streamlit Presentations with Quarto & UV

<div align="center">

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Quarto](https://img.shields.io/badge/Quarto-75AADB?style=for-the-badge&logo=quarto&logoColor=white)
![UV](https://img.shields.io/badge/UV-Package_Manager-6B47ED?style=for-the-badge)

</div>

> ✨ **A blazing-fast setup for building and running Streamlit applications embedded within Quarto presentations, powered by UV for high-performance Python environment management.**

---

## 📋 Table of Contents

- [💻 Prerequisites](#-prerequisites)
- [🛠️ Project Setup](#️-project-setup)
- [📁 Project Structure](#-project-structure)
- [▶️ Running Applications](#️-running-applications)
- [🔧 Troubleshooting](#-troubleshooting)
- [📦 Dependencies](#-dependencies)
- [🔗 References](#-references)

---

## 💻 Prerequisites

Before you begin, install these three essential tools:

### 🔷 Install UV (by Astral)

**UV** is an extremely fast Python package installer and resolver for creating virtual environments and managing dependencies.

🔗 **Learn more:** [github.com/astral-sh/uv](https://github.com/astral-sh/uv)

**macOS / Ubuntu (Shell):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**macOS (Homebrew):**
```bash
brew install uv
```

**Windows (PowerShell):**
```powershell
powershell -c "Invoke-RestMethod -Uri https://astral.sh/uv/install.ps1 -OutFile uv-install.ps1; .\uv-install.ps1; Remove-Item uv-install.ps1"
```

---

### 📚 Install Quarto

**Quarto** is the open-source scientific and technical publishing system for rendering presentations.

📥 **Installation:** Download the installer for your OS from the [Quarto Get Started](https://quarto.org/docs/get-started/) page.

✅ **Check Installation:**
```bash
quarto check
```

---

### 📦 Install Git

**Git** is a version control system for cloning this project.

**macOS (Homebrew):**
```bash
brew install git
```

**Ubuntu (apt):**
```bash
sudo apt update
sudo apt install git
```

**Windows:**

📥 Download and run the official installer from [git-scm.com](https://git-scm.com).

---

## 🛠️ Project Setup

Choose the path that best describes your situation:

### 🎯 Path A: Clone Existing Project (Recommended)

> **⚡ Fastest way to get started!**

#### 1️⃣ Clone the Project

```bash
git clone https://github.com/theAfricanQuant/speedykom_streamlit.git
```

#### 2️⃣ Navigate to Project Folder

```bash
cd speedykom_streamlit
```

#### 3️⃣ Create Virtual Environment

```bash
uv venv -p 3.12
```

#### 4️⃣ Activate the Environment

**macOS / Ubuntu (Bash/Zsh):**
```bash
source .venv/bin/activate
```

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
.venv\Scripts\activate.bat
```

> 💡 **Tip:** You should see `(.venv)` at the start of your shell prompt.

#### 5️⃣ Install All Dependencies

```bash
uv pip sync
```

✨ **Done!** Your environment is ready.

---

### 🆕 Path B: Start New Project from Scratch

#### 1️⃣ Create and Enter Project Folder

```bash
mkdir streamlit_presentations
cd streamlit_presentations
```

#### 2️⃣ Initialize Project

```bash
uv init -p 3.12
```

#### 3️⃣ Activate Environment

*(Same as Path A, Step 4)*

#### 4️⃣ Add All Dependencies

```bash
# Core Streamlit & Quarto dependencies
uv add streamlit jupyter ipykernel nbformat notebook pyyaml

# Data Science & ML Stack
uv add catboost dhis2 dhis2-py google-genai joblib kaggle lab matplotlib numpy optuna optuna-integration pandas scikit-learn seaborn

# Other tools
uv add python-dotenv
```

> 📝 **Note:** `uv add` automatically updates `pyproject.toml` and installs packages.

---

## 📁 Project Structure

Organize your apps into daily folders:

```bash
mkdir day_1 day_2 day_3
```

📂 **Project Layout:**
```
streamlit_presentations/
├── day_1/
│   ├── app1.py
│   ├── app2.py
│   └── ...
├── day_2/
├── day_3/
└── pyproject.toml
```

---

## ▶️ Running Applications

### 🎯 Option 1: Using `uv run` (Recommended)

> ✅ **Best practice:** No need to activate venv manually!

```bash
# Run a Streamlit app
uv run streamlit run day_1/app1.py

# Run Quarto preview
uv run quarto preview your-document.qmd
```

---

### 🎯 Option 2: Direct `streamlit run` (Venv Active)

Make sure your virtual environment is active first `(.venv)`:

```bash
# Activate first!
source .venv/bin/activate  # macOS/Linux
# or
.venv\Scripts\Activate.ps1  # Windows

# Run apps
streamlit run day_1/app1.py
streamlit run day_1/app2.py
streamlit run day_1/app3.py
streamlit run day_1/app4.py
streamlit run day_1/app5.py
streamlit run day_1/app6.py
streamlit run day_1/app7.py
streamlit run day_1/app8.py
streamlit run day_1/app9.py
streamlit run day_1/app10.py
```

---

### 📊 Running Quarto Presentations

```bash
# Using uv run (Recommended)
uv run quarto preview your-document.qmd

# Or with active venv
quarto preview your-document.qmd
```

---

## 🔧 Troubleshooting

### ⚠️ The Problem

Your `.venv` is activated, but Quarto or Streamlit can't find packages or uses system Python.

### ✅ The Easiest Fix (All Platforms)

**Always use `uv run`** — it handles everything automatically:

```bash
uv run streamlit run day_1/app1.py
uv run quarto preview your-document.qmd
```

---

### 🍎 macOS & Linux (zsh/bash)

#### Quick Fix (Current Session Only)

```bash
# 1. Activate venv
source .venv/bin/activate

# 2. Set Quarto Python path
export QUARTO_PYTHON=$(which python)

# 3. Run Quarto
quarto preview your-document.qmd
```

#### Permanent Fix (Add to ~/.zshrc)

Open `~/.zshrc` in your preferred editor:
```bash
nvim ~/.zshrc
# or use nano if you prefer
nano ~/.zshrc
```

Add this function:
```bash
# Smart venv activator for Quarto projects
activate_venv() {
    if [ -d ".venv" ]; then
        source .venv/bin/activate
        export QUARTO_PYTHON=$(which python)
        echo "✓ Activated .venv and set QUARTO_PYTHON"
    elif [ -d "venv" ]; then
        source venv/bin/activate
        export QUARTO_PYTHON=$(which python)
        echo "✓ Activated venv and set QUARTO_PYTHON"
    else
        echo "✗ No virtual environment found"
        return 1
    fi
}
```

Reload configuration:
```bash
source ~/.zshrc
```

**Usage:**
```bash
cd your-project
activate_venv
```

---

### 🪟 Windows (PowerShell)

#### Quick Fix (Current Session Only)

```powershell
# 1. Activate venv
.\.venv\Scripts\Activate.ps1

# 2. Set Quarto Python path
$env:QUARTO_PYTHON = (Get-Command python).Source

# 3. Run Quarto
quarto preview your-document.qmd
```

#### Permanent Fix (Add to PowerShell Profile)

Open profile:
```powershell
notepad $PROFILE
```

If file doesn't exist, create it first:
```powershell
New-Item -Path $PROFILE -Type File -Force
notepad $PROFILE
```

Add this function:
```powershell
# Smart venv activator for Quarto projects
function activate_venv {
    if (Test-Path .\.venv\Scripts\Activate.ps1) {
        .\.venv\Scripts\Activate.ps1
        $env:QUARTO_PYTHON = (Get-Command python).Source
        Write-Host "✓ Activated .venv and set QUARTO_PYTHON" -ForegroundColor Green
    } elseif (Test-Path .\venv\Scripts\Activate.ps1) {
        .\venv\Scripts\Activate.ps1
        $env:QUARTO_PYTHON = (Get-Command python).Source
        Write-Host "✓ Activated venv and set QUARTO_PYTHON" -ForegroundColor Green
    } else {
        Write-Warning "✗ No virtual environment found"
    }
}
```

Reload profile:
```powershell
. $PROFILE
```

> ⚠️ **Note:** If you get a script execution error, run this once:
> ```powershell
> Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**Usage:**
```powershell
cd your-project
activate_venv
```

---

## 📦 Dependencies

Here's why each dependency is included in `pyproject.toml`:

| Package | Purpose |
|---------|---------|
| 🎨 **streamlit** | Core library for building interactive web applications |
| 📓 **jupyter, ipykernel, nbformat** | Python execution engine for Quarto code blocks |
| 📄 **pyyaml** | Reading YAML configuration in Quarto documents |
| 🐼 **pandas, numpy** | Data manipulation and numerical computing |
| 📊 **matplotlib, seaborn** | Data visualization |
| 🤖 **scikit-learn** | Machine learning toolkit |
| 🚀 **catboost, optuna** | Advanced ML models and hyperparameter optimization |
| 🔬 **dhis2, dhis2-py** | Health information system integration |
| 🤖 **google-genai** | Google AI integration |
| 🔧 **joblib, kaggle, lab** | Job parallelization, Kaggle API, and Jupyter Lab |
| 🔑 **python-dotenv** | Environment variable management |

---

## 🔗 References

- **UV:** [github.com/astral-sh/uv](https://github.com/astral-sh/uv)
- **Quarto:** [quarto.org](https://quarto.org/)
- **Streamlit:** [streamlit.io](https://streamlit.io/)
- **Neovim:** [neovim.io](https://neovim.io/)
  - 📺 [The Only Video You Need to Get Started with Neovim](https://youtu.be/m8C0Cq9Uv9o)

---

## 📄 License

This project is provided as-is for educational and development purposes.

---

<div align="center">

### 🌟 Star this repo if you found it helpful!

**Made with ❤️ using Streamlit, Quarto, and UV**

</div>
