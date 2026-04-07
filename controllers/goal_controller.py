class GoalController:
    def __init__(self, goal_service):
        self.goal_service = goal_service

    def set_goal(self, user_id, goal_id, description, target):
        return self.goal_service.set_goal(user_id, goal_id, description, target)
