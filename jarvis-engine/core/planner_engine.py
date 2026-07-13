class PlannerEngine:

    def build_plan(self, request: str, context: dict):

        print("🧠 Building execution plan...")

        # simple intelligence v1
        if "login" in request.lower():
            return [
                "scan_auth_files",
                "locate_bug",
                "generate_patch",
                "apply_patch",
                "commit_changes"
            ]

        if "bug" in request.lower():
            return [
                "scan_project",
                "detect_issue",
                "generate_patch",
                "apply_patch",
                "commit_changes"
            ]

        # fallback generic
        return [
            "analyze_request",
            "search_codebase",
            "propose_fix"
        ]