import subprocess


class GitHubEngine:

    def search_and_clone(self, query):

        print(f"🔍 Searching GitHub for: {query}")

        # SIMULATION (tu peux brancher API après)
        repo_url = f"https://github.com/search?q={query}"

        print(f"📦 Would clone repo from: {repo_url}")

        return {
            "query": query,
            "repo": repo_url
        }