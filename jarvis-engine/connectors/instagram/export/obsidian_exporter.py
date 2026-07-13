from pathlib import Path


class ObsidianExporter:

    def __init__(self, vault_path):

        self.vault_path = Path(vault_path)

        self.vault_path.mkdir(parents=True, exist_ok=True)

    # =====================================================
    # EXPORT REEL → MARKDOWN
    # =====================================================
    def export(self, reel: dict):

        file_name = f"{reel['id']}.md"

        file_path = self.vault_path / file_name

        content = self._format(reel)

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        print(f"📝 Exported → {file_path}")

        return file_path

    # =====================================================
    # FORMAT OBSIDIAN NOTE
    # =====================================================
    def _format(self, reel: dict):

        return f"""# 🎬 Instagram Reel

## ID
{reel.get('id', '')}

## Author
{reel.get('author', '')}

## Caption
{reel.get('caption', '')}

## URL
{reel.get('url', '')}

---
Imported by Jarvis Instagram Pipeline
"""