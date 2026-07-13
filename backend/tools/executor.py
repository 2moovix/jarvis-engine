import subprocess
import os

def run_command(command: str):
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )
        return result.stdout if result.stdout else result.stderr
    except Exception as e:
        return str(e)


def open_vscode(path="."):
    try:
        subprocess.run(f"code {path}", shell=True)
        return "VS Code opened"
    except Exception as e:
        return str(e)


def create_file(path, content=""):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return f"File created: {path}"
    except Exception as e:
        return str(e)