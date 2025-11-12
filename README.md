Streamlit Presentations with Quarto & UV

This project provides a setup for building and running Streamlit applications, designed to be embedded within Quarto presentations. It is configured to use UV (by Astral) for high-performance Python environment and package management.

This guide will walk you through setting up your environment on Windows, macOS, or Ubuntu, installing dependencies, and running your applications.

1. Prerequisites

Before you begin, you need three tools installed on your system: UV, Quarto, and Git.

💻 Install UV (by Astral)

uv is an extremely fast Python package installer and resolver. We will use it to create our virtual environment and all dependencies.

macOS / Ubuntu (Shell):

curl -LsSf [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) | sh


macOS (Homebrew):

brew install uv


Windows (PowerShell):

powershell -c "Invoke-RestMethod -Uri [https://astral.sh/uv/install.ps1](https://astral.sh/uv/install.ps1) -OutFile uv-install.ps1; .\uv-install.ps1; Remove-Item uv-install.ps1"


📚 Install Quarto

Quarto is the open-source scientific and technical publishing system that will render your presentation.

Installation: Download the installer for your OS from the Quarto Get Started page.

Check Installation: To confirm Quarto is installed correctly, run:

quarto check


📦 Install Git

Git is a version control system used to "clone" (download) this project from a repository.

macOS (Homebrew):

brew install git


Ubuntu (apt):

sudo apt update
sudo apt install git


Windows:
Download and run the official installer from git-scm.com.

2. Project Setup with UV

Follow the path that best describes your situation.

Path A: You have this project (e.g., cloned from Git)

This is the fastest way to get started.

Clone the Project
Open your terminal, navigate to where you want to store the project, and use git clone.

git clone [https://github.com/theAfricanQuant/speedykom_streamlit.git](https://github.com/theAfricanQuant/speedykom_streamlit.git)


Navigate to the Project Folder
(The folder might be named speedykom_streamlit based on the repo name)

cd speedykom_streamlit


Create the Virtual Environment
This command creates a new virtual environment named .venv in your current directory, using Python 3.12.

uv venv -p 3.12


Activate the Environment
You must activate the environment in your shell session to use it.

macOS / Ubuntu (Bash/Zsh):

source .venv/bin/activate


Windows (PowerShell):

.venv\Scripts\Activate.ps1


Windows (Command Prompt / cmd):

.venv\Scripts\activate.bat


You should see (.venv) appear at the start of your shell prompt.

Install All Dependencies
Use uv pip sync to install all packages listed in pyproject.toml. This command is extremely fast and ensures your environment exactly matches the project's requirements.

uv pip sync


Path B: Starting a new project from scratch

Use these steps if you don't have a pyproject.toml file and want to create this project from zero.

Create and Enter Your Project Folder

mkdir streamlit_presentations
cd streamlit_presentations


Initialize the Project and Virtual Environment
The uv init command will create both a pyproject.toml file and a .venv virtual environment using Python 3.12.

uv init -p 3.12


Activate the Environment

macOS / Ubuntu (Bash/Zsh):

source .venv/bin/activate


Windows (PowerShell):

.venv\Scripts\Activate.ps1


Windows (Command Prompt / cmd):

.venv\Scripts\activate.bat


Add All Dependencies
Now, use uv add to install all the packages from the original pyproject.toml file.

# Core Streamlit & Quarto dependencies
uv add streamlit jupyter ipykernel nbformat notebook pyyaml

# Data Science & ML Stack
uv add catboost dhis2 dhis2-py google-genai joblib kaggle lab matplotlib numpy optuna optuna-integration pandas scikit-learn seaborn

# Other tools
uv add python-dotenv


Note: uv add automatically adds the packages to your pyproject.toml and installs them.

3. Create Your Project Structure

For this workshop, let's create a few directories to organize your apps.

# Run these commands from your project's root folder
mkdir day_1
mkdir day_2
mkdir day_3


You can now start adding your Streamlit app files (e.g., app1.py, app2.py) inside these folders.

4. Running Your Applications

There are two primary ways to run your apps: directly with the streamlit command (while the venv is active) or by using uv run.

Option 1: Using uv run (Recommended)

The uv run command executes a command using the virtual environment's packages, even if the venv isn't activated. This is a very robust way to ensure you're always using the correct dependencies.

# Example for a more complex app
uv run streamlit run day_3/prognosis_web_app.py


Option 2: Using streamlit run (Venv Active)

If you have already activated your environment (you see (.venv) in your prompt), you can call streamlit directly.

Here are some examples for the day_1 apps:

# Make sure your .venv is active first!
# source .venv/bin/activate (or Windows equivalent)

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


Running the Quarto Presentation

To render your Quarto document and preview it in a browser, run:

# Using uv run (Recommended)
uv run quarto preview your-document.qmd

# Or, if your venv is active
quarto preview your-document.qmd


5. Addendum: Fixing Python Path & Quarto Issues

The Problem: You have activated your .venv (you see (.venv) in your prompt), but when you run quarto preview or streamlit run, you get an error that the package isn't found, or the app uses your system-wide Python.

The Cause: This happens because Quarto (and sometimes your shell) is finding your system's Python in your PATH before it finds your virtual environment's Python.

Here are platform-specific fixes.

The Easiest Fix (All Platforms)

The simplest solution is to stop activating your environment and always use uv run. This command automatically runs your command within the context of the .venv, solving all path issues.

# This always works
uv run streamlit run day_1/app1.py

# This also always works
uv run quarto preview your-document.qmd


For macOS & Linux Users (zsh/bash)

If you prefer to manually activate your environment, you may need to explicitly tell Quarto which Python to use.

Quick Fix (For your current terminal session)

Run these commands every time you start working on the project.

# 1. Activate your virtual environment
source .venv/bin/activate

# 2. Tell Quarto to use the venv's Python
export QUARTO_PYTHON=$(which python)

# 3. Now run Quarto
quarto preview your-document.qmd


Permanent Fix (Recommended for zsh users)

To avoid typing this every time, you can add a smart function to your ~/.zshrc file that handles activation and sets the QUARTO_PYTHON variable automatically.

Add this function to your ~/.zshrc file:
Open ~/.zshrc in a text editor (e.g., nano ~/.zshrc) and add the following code block at the end.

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


Reload your Zsh configuration:
Run this in your terminal to apply the changes.

source ~/.zshrc


How to Use:
Now, when you cd into your project folder, just run the new command:

activate_venv


This will activate the venv and set the Quarto path correctly in one step.

For Windows Users (PowerShell)

The problem and solution are similar for Windows.

Quick Fix (For your current PowerShell session)

Run these commands every time you start working on the project.

# 1. Activate your virtual environment
.\.venv\Scripts\Activate.ps1

# 2. Tell Quarto to use the venv's Python
$env:QUARTO_PYTHON = (Get-Command python).Source

# 3. Now run Quarto
quarto preview your-document.qmd


Permanent Fix (Recommended for PowerShell users)

You can add a function to your PowerShell $PROFILE (the equivalent of .zshrc).

Find & Open Your Profile:
Run notepad $PROFILE in PowerShell. If it says the file doesn't exist, run New-Item -Path $PROFILE -Type File -Force first, then run notepad $PROFILE again.

Add this function to your $PROFILE file:
Paste the following code into the Notepad file and save it.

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


Reload your PowerShell profile:
Close and reopen PowerShell, or run . $PROFILE in your current session.

(Note: If you get an error about scripts being disabled, run this command once: Set-ExecutionPolicy RemoteSigned -Scope CurrentUser and press 'Y' to approve.)

How to Use:
Now, when you cd into your project folder, just run the new command:

activate_venv


6. Why These Dependencies?

The pyproject.toml file includes several key packages. Here’s why they are necessary:

streamlit: The core library for building your interactive web applications.

jupyter, ipykernel, nbformat: Provides the "kernel" (the Python execution engine) that Quarto uses to run your Python code blocks within the .qmd file.

pyyaml: A library for reading YAML files. Quarto documents use a YAML header (at the top, between ---) for configuration.

(Other packages): The file also includes a robust set of tools for data science (pandas, numpy, scikit-learn), plotting (matplotlib, seaborn), and machine learning (catboost, optuna), making this a complete environment for data analysis and presentation.

7. References

UV: https://github.com/astral-sh/uv

Quarto: https://quarto.org/

Streamlit: https://streamlit.io/
