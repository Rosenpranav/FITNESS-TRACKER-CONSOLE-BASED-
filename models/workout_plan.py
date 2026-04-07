class WorkoutPlan:
    def __init__(self, plan_id, name, activities):
        self.plan_id = plan_id
        self.name = name
        self.activities = activities 

    def __str__(self):
        return f'WorkoutPlan({self.name}, Activities: {self.activities})'
