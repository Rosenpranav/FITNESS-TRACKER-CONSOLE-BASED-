class GoalRepository:
    def __init__(self):
        self.goals = []

    def add_goal(self, goal):
        self.goals.append(goal)

    def get_goals_by_user(self, user_id):
        return [g for g in self.goals if g.user_id == user_id]
