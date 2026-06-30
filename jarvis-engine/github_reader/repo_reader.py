import os

# ⚠️ CHANGE ICI vers TON vrai repo Volario
REPO_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "volario"))

def load_repo_files():
    repo_files = {}

    if not os.path.exists(REPO_PATH):
        print("❌ Repo path not found:", REPO_PATH)
        return repo_files

    for root, dirs, files in os.walk(REPO_PATH):
        for file in files:
            if file.endswith(".py"):
                path = os.path.join(root, file)

                with open(path, "r", encoding="utf-8") as f:
                    repo_files[path] = f.read()

    return repo_files


def get_repo_context():
    files = load_repo_files()

    print(f"📦 Loaded {len(files)} Python files from repo")

    return files