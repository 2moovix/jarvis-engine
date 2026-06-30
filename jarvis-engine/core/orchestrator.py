import sys
import os
import traceback
from datetime import datetime

# 🔧 FIX IMPORT PATH (OBLIGATOIRE POUR PROJET LOCAL)
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from patch_generator import generate_patch
from obsidian_logger import log_patch
from github_reader.repo_reader import get_repo_context


# 🧠 LOG SYSTEM SIMPLE
def log_system(message: str):
    time = datetime.now().strftime("%H:%M:%S")
    print(f"[{time}] {message}")


# 🧠 CORE RUN FUNCTION
def run(user_input: str):
    try:
        log_system("Reading repo context...")

        repo_context = get_repo_context()

        log_system(f"Repo loaded ({len(repo_context)} files)")

        log_system(f"Processing request: {user_input}")

        # 🧠 PATCH GENERATION
        patch = generate_patch(user_input)

        log_system("Patch generated")

        print("\n📦 PATCH OUTPUT")
        print("=" * 40)
        print(patch)
        print("=" * 40)

        # 📚 OBSIDIAN MEMORY WRITE
        log_system("Writing to Obsidian memory...")

        log_patch(patch)

        log_system("Done successfully ✅")

    except Exception as e:
        log_system("ERROR OCCURED ❌")
        print(traceback.format_exc())


# 🔁 MAIN LOOP (AGENT MODE)
if __name__ == "__main__":
    log_system("Jarvis Engine started 🚀")

    while True:
        try:
            user_input = input("\nJarvis > ")

            if user_input.lower() in ["exit", "quit"]:
                log_system("Shutting down...")
                break

            run(user_input)

        except KeyboardInterrupt:
            print("\nStopping Jarvis...")
            break