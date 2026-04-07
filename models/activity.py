from datetime import datetime

class Activity:
    def __init__(self, activity_id, user_id, type, duration_minutes, calories_burned, date=None):
        self.activity_id = activity_id
        self.user_id = user_id
        self.type = type
        self.duration_minutes = duration_minutes
        self.calories_burned = calories_burned
        self.date = date or datetime.now()

    def __str__(self):
        return f'{self.type} for {self.duration_minutes} mins, {self.calories_burned} kcal'
