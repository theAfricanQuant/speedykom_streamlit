# Streamlit Presentations with Quarto

This project provides a setup for building and running Streamlit applications inside Quarto presentations. It is configured to use **UV (by Astral)** for high-performance environment management.

This guide will walk you through:

1.  Installing prerequisites (UV and Quarto).
2.  Setting up the Python virtual environment with `uv`.
3.  Understanding the project dependencies.
4.  Running your Quarto presentation or Streamlit app.
5.  Troubleshooting common Python path issues, especially for `zsh` users.

## 1\. Prerequisites

Before you begin, you need two tools installed on your system: **UV** and **Quarto**.

### UV (by Astral)

`uv` is an extremely fast Python package installer and resolver. We will use it to create our virtual environment and install dependencies.

**To install `uv` globally (Recommended):**

  * **macOS / Linux (Shell):**
    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    ```
  * **macOS (Homebrew):**
    ```bash
    brew install uv
    ```
  * **Windows (PowerShell):**
    ```powershell
    powershell -c "Invoke-RestMethod -Uri https://astral.sh/uv/install.ps1 -OutFile uv-install.ps1; .\uv-install.ps1; Remove-Item uv-install.ps1"
    ```

### Quarto

Quarto is the open-source scientific and technical publishing system that will render your presentation.

  * **Installation:** Download the installer from the [Quarto Get Started page](https://quarto.org/docs/get-started/).
  * **Check Installation:** To confirm Quarto is installed correctly and can find its dependencies, run:
    ```bash
    quarto check
    ```

## 2\. Project Setup with UV

Follow these steps to create a new virtual environment, activate it, and install the required packages.

1.  **Create the Virtual Environment**
    This project requires Python 3.12 or newer (as defined in `pyproject.toml`). Use `uv` to create a virtual environment named `.venv` using Python 3.12.

    ```bash
    # This command finds your Python 3.12 installation
    uv venv -p 3.12

    # If that fails, you can try `python3.12`
    # uv venv -p python3.12
    ```

2.  **Activate the Environment**
    You must activate the environment in your shell session to use it.

      * **macOS / Linux:**
        ```bash
        source .venv/bin/activate
        ```
      * **Windows (PowerShell):**
        ```powershell
        .venv\Scripts\Activate.ps1
        ```

    You should see `(.venv)` appear in your shell prompt.

3.  **Install Dependencies**
    Now that your environment is active, use `uv` to install all the dependencies listed in `pyproject.toml`. The `uv pip sync` command is the fastest way to do this, as it ensures your environment matches the project file exactly.

    ```bash
    uv pip sync
    ```

    *Note: If you were adding a new package to the project, you would use `uv add <package-name>` (e.g., `uv add pandas`).*

## 3\. Why These Dependencies?

This project includes several key packages in the `pyproject.toml` file. Here’s why each one is necessary:

  * `ipykernel`: Provides the "kernel" (the Python execution engine) that Quarto and Jupyter use to run your Python code blocks within the `.qmd` file.
  * `jupyter`: Quarto uses the Jupyter infrastructure as its default engine to execute code. This is essential for Quarto to be able to run Python.
  * `pyyaml`: A Python library for reading and writing YAML files. Quarto documents use a YAML "header" (the part at the top between `---`) for configuration.
  * `streamlit`: The core library for your interactive web application. This is what you're building with\!

## 4\. Running Your Project

With your environment active (`source .venv/bin/activate`), you can run your app or presentation.

  * **To run the Quarto Presentation:**
    ```bash
    quarto preview your-document.qmd
    ```
  * **To run the Streamlit App directly:**
    ```bash
    streamlit run your_app.py
    ```

-----

## Addendum: Fixing Python Paths (for Zsh Users)

**The Problem:** You have installed Streamlit and activated your `.venv` (you see `(.venv)` in your prompt), but when you run `quarto preview` or `streamlit run`, you get an error that the package isn't found, or the app uses your system-wide Python (e.g., the one installed by Homebrew).

**The Cause:** This happens because Quarto (and sometimes the `streamlit` command) is finding your system's Python in your `PATH` before it finds your virtual environment's Python.

### Quick Fix (For your current terminal session)

Run these commands *every time* you start working on the project.

```bash
# 1. Activate your virtual environment
source .venv/bin/activate

# 2. Tell Quarto to use the venv's Python
export QUARTO_PYTHON=$(which python)

# 3. Now run Quarto
quarto preview your-document.qmd
```

This forces Quarto to use the Python at `.../.venv/bin/python`, which is exactly what you want.

### Permanent Fix (Recommended: Zsh Function)

To avoid typing this every time, you can add a smart function to your `~/.zshrc` file that handles activation and sets the `QUARTO_PYTHON` variable automatically.

1.  **Add this function to your `~/.zshrc` file:**
    Open `~/.zshrc` in a text editor and add the following code block at the end.

    ```bash
    # Smart venv activator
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

    # Optional: auto-activate when entering a directory
    autoload -U add-zsh-hook
    load_venv() {
        if [[ -f .venv/bin/activate ]]; then
            source .venv/bin/activate
            export QUARTO_PYTHON=$(which python)
        fi
    }
    add-zsh-hook chpwd load_venv
    ```

2.  **Reload your Zsh configuration:**
    Run this in your terminal to apply the changes.

    ```bash
    source ~/.zshrc
    ```

**How to Use:**

  * **Automatic Activation (Recommended):** The `chpwd` hook you added will automatically run `load_venv` every time you change directories (`cd`). If it finds a `.venv/bin/activate` file in your new directory, it will automatically source it and set `QUARTO_PYTHON`.
  * **Manual Activation:** If you prefer not to use the auto-activation, you can just run the manual function `activate_venv` whenever you are in the project folder.

## 5\. References

  * **UV:** [https://github.com/astral-sh/uv](https://github.com/astral-sh/uv)
  * **Quarto:** [https://quarto.org/](https://quarto.org/)
  * **Streamlit:** [https://streamlit.io/](https://streamlit.io/)

