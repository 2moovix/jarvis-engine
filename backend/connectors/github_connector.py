import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

headers = {
    "Authorization": f"token {token}"
}

repo = "2moovix/Volario"

r = requests.get(
    f"https://api.github.com/repos/{repo}",
    headers=headers
)

print(r.status_code)
print(r.text)

class GitHubConnector:

    def __init__(self, token, repo):
        self.token = token
        self.repo = repo
        self.base_url = "https://api.github.com"

    # ----------------------------
    # HEADERS AUTH
    # ----------------------------
    def headers(self):
        return {
            "Authorization": f"token {self.token}",
            "Accept": "application/vnd.github.v3+json"
        }

    # ----------------------------
    # GET DEFAULT BRANCH
    # ----------------------------
    def get_default_branch(self):

        url = f"{self.base_url}/repos/{self.repo}"

        r = requests.get(url, headers=self.headers())

        if r.status_code != 200:
            return None

        data = r.json()
        return data.get("default_branch", "main")

    # ----------------------------
    # GET REPO TREE
    # ----------------------------
    def get_repo_content(self):

        branch = self.get_default_branch()

        if not branch:
            return {"error": "Cannot detect default branch"}

        url = f"{self.base_url}/repos/{self.repo}/git/trees/{branch}?recursive=1"

        r = requests.get(url, headers=self.headers())

        if r.status_code != 200:
            return {"error": r.text}

        return r.json()

    # ----------------------------
    # READ FILE CONTENT
    # ----------------------------
    def get_file(self, path):

        branch = self.get_default_branch()

        if not branch:
            branch = "main"

        url = f"https://raw.githubusercontent.com/{self.repo}/{branch}/{path}"

        r = requests.get(url)

        if r.status_code != 200:
            return None

        return r.text

    # ----------------------------
    # ANALYZE REPO (CTO MODE)
    # ----------------------------
    def analyze_repo(self):

        tree = self.get_repo_content()

        if not isinstance(tree, dict) or "tree" not in tree:
            return tree

        python_files = [
            f for f in tree["tree"]
            if f.get("path", "").endswith(".py")
        ]

        analysis = []

        for f in python_files[:25]:

            content = self.get_file(f["path"])

            if not content:
                continue

            analysis.append({
                "file": f["path"],
                "lines": len(content.split("\n")),
                "preview": content[:300]
            })

        return {
            "repo": self.repo,
            "files_analyzed": len(analysis),
            "analysis": analysis
        }