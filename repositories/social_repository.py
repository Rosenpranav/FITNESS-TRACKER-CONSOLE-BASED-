class SocialRepository:
    def __init__(self):
        self.connections = []

    def add_connection(self, connection):
        self.connections.append(connection)

    def get_friends_of_user(self, user_id):
        return [c.friend_id for c in self.connections if c.user_id == user_id]
