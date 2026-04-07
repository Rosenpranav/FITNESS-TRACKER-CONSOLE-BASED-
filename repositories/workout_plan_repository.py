class WorkoutPlanRepository:
    def __init__(self):
        self.plans = []

    def add_plan(self, plan):
        self.plans.append(plan)

    def list_plans(self):
        return self.plans
