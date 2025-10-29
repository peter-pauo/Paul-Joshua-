import uuid

class User:
    def __init__(self, username):
        self.id = str(uuid.uuid4())
        self.username = username
        self.videos = []

    def to_dict(self):
        return {
            "id": self.id,
            "username": self.username,
            "videos": [video.id for video in self.videos]
        }

    @staticmethod
    def from_dict(data):
        user = User(data['username'])
        user.id = data['id']
        return user
