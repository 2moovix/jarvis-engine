import copy


class ExperimentEngine:

    def __init__(self, planner, evaluator=None):

        self.planner = planner
        self.evaluator = evaluator or self.default_evaluator

    # =====================================================
    # MAIN ENTRY
    # =====================================================
    def generate_plans(self, request: str, brain_output: dict):

        print("\n🧪 EXPERIMENT ENGINE → generating plans")

        # 1. base plan
        base_plan = self.planner.build_plan(request, brain_output)

        # 2. variations
        plan_a = base_plan

        plan_b = self._modify_plan(base_plan, strategy="safe")

        plan_c = self._modify_plan(base_plan, strategy="aggressive")

        return {
            "A": plan_a,
            "B": plan_b,
            "C": plan_c
        }

    # =====================================================
    # PLAN VARIATIONS
    # =====================================================
    def _modify_plan(self, plan, strategy="safe"):

        new_plan = copy.deepcopy(plan)

        if strategy == "safe":

            # reduce risk steps
            new_plan = [step for step in new_plan if "commit" not in step]

        elif strategy == "aggressive":

            # add extra optimization step
            new_plan.append("optimize_execution")

        return new_plan

    # =====================================================
    # EVALUATION
    # =====================================================
    def evaluate_plans(self, plans: dict, context: dict):

        scores = {}

        for name, plan in plans.items():

            score = self.evaluator(plan, context)
            scores[name] = score

            print(f"📊 Plan {name} score: {score}")

        best = max(scores, key=scores.get)

        return best, plans[best]

    # =====================================================
    # DEFAULT EVALUATOR
    # =====================================================
    def default_evaluator(self, plan, context):

        score = 0

        # fewer steps = safer
        score += max(0, 10 - len(plan))

        # reward github usage if needed
        if context.get("decision") == "github":
            score += 3

        # penalize risky operations
        for step in plan:
            if "delete" in step or "overwrite" in step:
                score -= 5

        return score