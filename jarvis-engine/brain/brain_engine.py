class BrainEngine:

    def __init__(self, context_builder=None):
        self.context_builder = context_builder

    # =========================================================
    # MAIN ENTRY
    # =========================================================
    def think(self, user_request: str):

        print("\n🧠 INPUT:", user_request)

        # -----------------------------
        # 1. CONTEXT
        # -----------------------------
        context = self._build_context(user_request)

        # -----------------------------
        # 2. INTENT ANALYSIS
        # -----------------------------
        intent = self._analyze_intent(user_request)

        # -----------------------------
        # 3. PLANNING
        # -----------------------------
        plan = self._build_plan(user_request, intent, context)

        # -----------------------------
        # 4. RISK ANALYSIS
        # -----------------------------
        risk = self._assess_risk(plan, context, user_request)

        # -----------------------------
        # 5. DECISION ENGINE
        # -----------------------------
        decision = self._decide(intent, risk)

        # -----------------------------
        # FINAL OUTPUT (STRICT FORMAT FOR ACTION ENGINE)
        # -----------------------------
        output = {
            "request": user_request,
            "context": context,
            "intent": intent,
            "plan": plan,
            "risk": risk,
            "decision": decision
        }

        print("\n🧠 BRAIN OUTPUT:", output)

        return output

    # =========================================================
    # CONTEXT BUILDER
    # =========================================================
    def _build_context(self, request):

        if not self.context_builder:
            return {
                "user_request": request,
                "status": "no_context_builder"
            }

        print("\n🧠 Building context...")
        return self.context_builder.build(request)

    # =========================================================
    # INTENT ANALYSIS
    # =========================================================
    def _analyze_intent(self, request: str):

        r = request.lower()

        if any(w in r for w in ["fix", "bug", "error", "issue"]):
            return "bug_fix"

        if any(w in r for w in ["add", "create", "implement", "build"]):
            return "feature_add"

        if any(w in r for w in ["refactor", "clean", "optimize"]):
            return "refactor"

        if any(w in r for w in ["delete", "remove"]):
            return "destructive"

        return "general"

    # =========================================================
    # PLANNING ENGINE (IMPORTANT)
    # =========================================================
    def _build_plan(self, request, intent, context):

        base_plans = {

            "bug_fix": [
                "analyze codebase related to request",
                "identify root cause",
                "locate failing logic",
                "apply minimal safe patch",
                "validate fix impact"
            ],

            "feature_add": [
                "understand feature requirements",
                "locate integration points",
                "design implementation plan",
                "implement feature",
                "verify system compatibility"
            ],

            "refactor": [
                "analyze current architecture",
                "identify improvement points",
                "design cleaner structure",
                "apply refactor safely",
                "ensure no regression"
            ],

            "destructive": [
                "confirm deletion scope",
                "analyze dependencies",
                "verify safe removal",
                "execute deletion",
                "check system integrity"
            ],

            "general": [
                "analyze request",
                "search context",
                "determine best action"
            ]
        }

        plan = base_plans.get(intent, base_plans["general"])

        print("🧠 Plan created:", plan)

        return plan

    # =========================================================
    # RISK ENGINE (PRODUCTION VERSION)
    # =========================================================
    def _assess_risk(self, plan, context, request: str):

        print("⚠️ Assessing risk...")

        r = request.lower()
        ctx = str(context).lower()

        score = 0

        critical = {
            "auth", "login", "token", "password",
            "db", "database", "memory",
            "delete", "remove", "drop",
            "git", "commit", "push",
            "security", "permission"
        }

        medium = {
            "refactor", "api", "backend",
            "engine", "parser", "brain",
            "context", "router"
        }

        # request risk
        score += sum(3 for w in critical if w in r)
        score += sum(1 for w in medium if w in r)

        # plan complexity
        if plan and len(plan) >= 5:
            score += 2

        # context sensitivity
        if "auth" in ctx: score += 2
        if "memory" in ctx: score += 2
        if "git" in ctx: score += 1

        # classification
        if score >= 6:
            return {
                "level": "high",
                "score": score,
                "action": "require_human_approval"
            }

        if score >= 3:
            return {
                "level": "medium",
                "score": score,
                "action": "warn_user"
            }

        return {
            "level": "low",
            "score": score,
            "action": "safe_execute"
        }

    # =========================================================
    # DECISION ENGINE
    # =========================================================
    def _decide(self, intent, risk):

        if intent == "general":
            return "conversation"

        if risk["level"] == "high":
            return "review_required"

        if risk["level"] == "medium":
            return "patch_with_warning"

        return "patch"