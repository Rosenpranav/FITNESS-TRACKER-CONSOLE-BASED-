class UserController:
    def __init__(self, user_service):
        self.user_service = user_service

    def create_user(self, user_id, name, age, email):
        return self.user_service.create_user(user_id, name, age, email)

    def get_user(self, user_id):
        return self.user_service.get_user(user_id)
