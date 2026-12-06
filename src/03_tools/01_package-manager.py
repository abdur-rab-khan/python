"""
PACKAGE MANAGERS — plain-words notes

UV and PIP install packages and manage Python versions.

Quick contents: uv versions, uv projects, uv tools, pip,
               requirements.txt, virtual environments
"""

# ══════════════ 1. UV — PYTHON VERSIONS ══════════════

# uv can install and switch Python versions per project.
#
# uv python list            list available versions
# uv python install <ver>   install a version
# uv python upgrade         update to the latest patch
# uv python pin <ver>       lock the version for this project
# uv python dir             show where versions are stored
# uv python uninstall <ver> remove a version

# ══════════════ 2. UV — PROJECTS ══════════════

# Like "npm init". Creates the project files.
#
# uv init -p <ver> --no-package --name <name>
# uv add [--dev] <pkg>   add a package
# uv remove <pkg>        remove a package
# uv sync                install everything (like npm install)
# uv tree                show the dependency tree
# uv venv -p <ver>       create a virtual environment
# uv lock                create the lock file

# ══════════════ 3. UV — TOOLS ══════════════

# Like npx / bunx: run a tool without installing it.
#
# uvx ruff                 run ruff once
# uv tool install <tool>   install a tool for all projects
# uv tool list             list installed tools
# uv tool upgrade <tool>   upgrade a tool
# uv tool uninstall <tool> remove a tool

# ══════════════ 4. UV — COMMON ══════════════

# uv run <script>   run a script, module, or installed cli tool

# ══════════════ 5. PIP — PACKAGES ══════════════

# python -m pip install <pkg>            install
# python -m pip install --upgrade <pkg>  upgrade
# python -m pip uninstall <pkg>          remove
# python -m pip list                     list installed
# python -m pip show <pkg>               show details
# python -m pip check                    check for conflicts

# ══════════════ 6. PIP — DEPENDENCIES FILE ══════════════

# python -m pip install -r requirements.txt   install from file
# python -m pip freeze > requirements.txt     save installed versions
# python -m pip freeze                        show exact versions

# ══════════════ 7. VIRTUAL ENVIRONMENTS ══════════════

# python -m venv .venv          create
# .venv\Scripts\Activate.ps1     activate (Windows PowerShell)
# deactivate                     leave

# ══════════════ 8. THINGS TO REMEMBER ══════════════

# - pip installs packages, NOT Python versions.
# - Always use "python -m pip" so it uses the right interpreter.
# - requirements.txt is a simple list, not a real lock file.
# - Prefer a virtual environment over global installs.
