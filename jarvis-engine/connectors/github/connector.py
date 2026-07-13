from connectors.base.base_connector import BaseConnector

from github.repository_scanner import RepositoryScanner
from git.commit_engine import CommitEngine
from git.diff_engine import DiffEngine


class GitHubConnector(BaseConnector):

    def __init__(self, repo_path=None):

        super().__init__("github")

        # -------------------------
        # DEFAULT SAFE PATH
        # -------------------------
        if repo_path is None:
            repo_path = r"C:\Users\thoma\JarvisOS\jarvis-engine"

        self.repo_path = repo_path

        # -------------------------
        # CORE ENGINES
        # -------------------------
        self.scanner = None
        self.commit_engine = None
        self.diff_engine = None

        self._init_engines()

    # =====================================================
    # INIT ENGINES (SAFE)
    # =====================================================

    def _init_engines(self):

        try:
            self.scanner = RepositoryScanner(self.repo_path)
        except Exception as e:
            print(f"⚠️ Scanner init error: {e}")
            self.scanner = None

        try:
            self.commit_engine = CommitEngine(self.repo_path)
        except Exception as e:
            print(f"⚠️ CommitEngine init error: {e}")
            self.commit_engine = None

        try:
            self.diff_engine = DiffEngine()
        except Exception as e:
            print(f"⚠️ DiffEngine init error: {e}")
            self.diff_engine = None

    # =====================================================
    # CONNECTION
    # =====================================================

    def connect(self):

        self.connected = True
        print("✅ GitHub Connector connected")

        return True

    def disconnect(self):

        self.connected = False
        print("🔌 GitHub Connector disconnected")

    def status(self):

        return {
            "connected": self.connected,
            "repo_path": self.repo_path,
            "scanner": self.scanner is not None,
            "commit_engine": self.commit_engine is not None,
            "diff_engine": self.diff_engine is not None
        }

    # =====================================================
    # SCAN
    # =====================================================

    def scan_repository(self):

        if not self.scanner:
            return {"error": "Scanner not initialized"}

        print("📦 Scanning repository...")

        return self.scanner.scan()

    # =====================================================
    # SYNC
    # =====================================================

    def sync(self):

        print("🔄 GitHub Sync")

        return self.scan_repository()

    # =====================================================
    # SEARCH
    # =====================================================

    def search(self, query):

        print(f"🔍 Searching GitHub: {query}")

        return {
            "query": query,
            "results": []
        }

    # =====================================================
    # ANALYZE
    # =====================================================

    def analyze(self, repo=None):

        print(f"🧠 Analyzing repository...")

        return self.scan_repository()

    # =====================================================
    # DIFF
    # =====================================================

    def generate_diff(self, old, new):

        if not self.diff_engine:
            return None

        return self.diff_engine.generate(old, new)

    # =====================================================
    # COMMIT
    # =====================================================

    def commit(self, patch):

        if not self.commit_engine:
            return {"error": "CommitEngine not initialized"}

        return self.commit_engine.execute(patch)