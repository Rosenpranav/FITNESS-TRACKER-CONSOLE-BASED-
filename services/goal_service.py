class GoalService:
    def __init__(self, goal_repo, user_repo):
        self.goal_repo = goal_repo
        self.user_repo = user_repo

    def set_goal(self, user_id, goal_id, description, target):
        from models.goal import Goal
        goal = Goal(goal_id, user_id, description, target)
        self.goal_repo.add_goal(goal)
        user = self.user_repo.get_user_by_id(user_id)
        if user:
            user.goals.append(goal)
        return goal
