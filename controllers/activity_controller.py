class ActivityController:
    def __init__(self, activity_service):
        self.activity_service = activity_service

    def log_activity(self, user_id, activity_id, type, duration, calories):
        return self.activity_service.log_activity(user_id, activity_id, type, duration, calories)
