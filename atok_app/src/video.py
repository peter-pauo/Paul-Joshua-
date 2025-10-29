import uuid

class Video:
    def __init__(self, title, author):
        self.id = str(uuid.uuid4())
        self.title = title
        self.author = author
        self.likes = 0

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author.username,
            "likes": self.likes
        }

    @staticmethod
    def from_dict(data, users):
        author = next((user for user in users if user.username == data['author']), None)
        video = Video(data['title'], author)
        video.id = data['id']
        video.likes = data['likes']
        return video
