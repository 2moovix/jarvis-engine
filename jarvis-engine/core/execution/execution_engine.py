import subprocess


class ExecutionEngine:

    def run_project(self, path):

        print(f"⚙️ Running project: {path}")

        try:
            result = subprocess.run(
                ["python", path],
                capture_output=True,
                text=True
            )

            return {
                "stdout": result.stdout,
                "stderr": result.stderr
            }

        except Exception as e:
            return {"error": str(e)}