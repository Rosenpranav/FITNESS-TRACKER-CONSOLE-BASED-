class Goal:
    def __init__(self, goal_id, user_id, description, target, progress=0):
        self.goal_id = goal_id
        self.user_id = user_id
        self.description = description
        self.target = target
        self.progress = progress

    def __str__(self):
        return f'Goal({self.description}, Progress: {self.progress}/{self.target})'
