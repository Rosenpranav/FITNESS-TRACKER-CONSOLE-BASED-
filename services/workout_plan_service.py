class WorkoutPlanService:
    def __init__(self, plan_repo):
        self.plan_repo = plan_repo

    def create_plan(self, plan_id, name, activities):
        from models.workout_plan import WorkoutPlan
        plan = WorkoutPlan(plan_id, name, activities)
        self.plan_repo.add_plan(plan)
        return plan
