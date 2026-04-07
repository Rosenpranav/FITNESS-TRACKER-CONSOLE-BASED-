class SocialConnection:
    def __init__(self, user_id, friend_id):
        self.user_id = user_id
        self.friend_id = friend_id

    def __str__(self):
        return f'User {self.user_id} is connected with User {self.friend_id}'
