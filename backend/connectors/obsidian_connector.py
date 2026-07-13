import os

class ObsidianConnector:

    def __init__(self, vault_path=None):
        self.vault_path = vault_path or r"C:\Users\thoma\Documents\Jarvis Vault"

    # ----------------------------
    # LIRE TOUT LE VAULT
    # ----------------------------
    def read_vault(self):

        notes = []

        for root, dirs, files in os.walk(self.vault_path):
            for file in files:
                if file.endswith(".md"):

                    path = os.path.join(root, file)

                    with open(path, "r", encoding="utf-8") as f:
                        content = f.read()

                    notes.append({
                        "file": file,
                        "path": path,
                        "content": content
                    })

        return notes

    # ----------------------------
    # RECHERCHE SIMPLE
    # ----------------------------
    def search(self, query: str):

        results = []
        query = query.lower()

        notes = self.read_vault()

        for note in notes:
            if query in note["content"].lower():
                results.append(note)

        return results

    # ----------------------------
    # GET CONTEXT JARVIS
    # ----------------------------
    def get_context(self):

        notes = self.read_vault()

        context = "OBSIDIAN VAULT CONTEXT:\n\n"

        for note in notes:
            context += f"FILE: {note['file']}\n"
            context += f"{note['content']}\n\n"

        return context