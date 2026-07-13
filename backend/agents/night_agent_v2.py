import os
from datetime import datetime

PROJECT_PATH = "C:/Users/thoma/Volario"
OUTPUT_FILE = "backend/reports/night_report.txt"


def scan_files():
    files_list = []

    for root, dirs, files in os.walk(PROJECT_PATH):
        for f in files:
            if f.endswith((".py", ".js", ".ts", ".json")):
                full_path = os.path.join(root, f)
                files_list.append(full_path)

    return files_list


def analyze_files(files):
    analysis = []

    for file in files[:30]:  # limite sécurité
        try:
            with open(file, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()

            size = len(content)

            analysis.append({
                "file": file,
                "size": size,
                "lines": content.count("\n")
            })

        except:
            continue

    return analysis


def generate_report(analysis):
    report = []
    report.append("🌙 NIGHT AGENT V2 REPORT")
    report.append("=" * 40)
    report.append(f"Date: {datetime.now()}")
    report.append("")

    report.append("📊 FILE ANALYSIS:\n")

    for a in analysis:
        report.append(f"- {a['file']}")
        report.append(f"  lines: {a['lines']} | size: {a['size']}")
        report.append("")

    report.append("\n🧠 CTO INSIGHTS:")
    report.append("- Vérifier architecture backend/frontend")
    report.append("- Identifier duplication de code")
    report.append("- Optimiser UI/UX Volario")
    report.append("- Ajouter tracking utilisateur fitness")

    return "\n".join(report)


def save_report(text):
    os.makedirs("backend/reports", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    print("🌙 Night Agent V2 started...")

    files = scan_files()
    analysis = analyze_files(files)
    report = generate_report(analysis)

    save_report(report)

    print("✅ Report generated -> backend/reports/night_report.txt")


if __name__ == "__main__":
    main()