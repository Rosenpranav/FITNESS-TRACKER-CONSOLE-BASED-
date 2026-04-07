class SocialController:
    def __init__(self, social_service):
        self.social_service = social_service

    def add_friend(self, user_id, friend_id):
        return self.social_service.add_friend(user_id, friend_id)
