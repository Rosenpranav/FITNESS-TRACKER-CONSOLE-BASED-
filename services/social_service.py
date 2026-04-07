class SocialService:
    def __init__(self, social_repo):
        self.social_repo = social_repo

    def add_friend(self, user_id, friend_id):
        from models.social import SocialConnection
        connection = SocialConnection(user_id, friend_id)
        self.social_repo.add_connection(connection)
        return connection
