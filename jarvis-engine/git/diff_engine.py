import difflib


class DiffEngine:

    def generate(self, old_text: str, new_text: str):

        diff = difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile="before.py",
            tofile="after.py",
            lineterm=""
        )

        return "\n".join(diff)