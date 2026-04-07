class ActivityService:
    def __init__(self, activity_repo, user_repo):
        self.activity_repo = activity_repo
        self.user_repo = user_repo

    def log_activity(self, user_id, activity_id, type, duration, calories):
        from models.activity import Activity
        activity = Activity(activity_id, user_id, type, duration, calories)
        self.activity_repo.add_activity(activity)
        user = self.user_repo.get_user_by_id(user_id)
        if user:
            user.activities.append(activity)
        return activity
