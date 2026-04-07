class WorkoutPlanController:
    def __init__(self, plan_service):
        self.plan_service = plan_service

    def create_plan(self, plan_id, name, activities):
        return self.plan_service.create_plan(plan_id, name, activities)
