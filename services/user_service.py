class UserService:
    def __init__(self, user_repo):
        self.user_repo = user_repo

    def create_user(self, user_id, name, age, email):
        from models.user import User
        user = User(user_id, name, age, email)
        self.user_repo.add_user(user)
        return user

    def get_user(self, user_id):
        return self.user_repo.get_user_by_id(user_id)
