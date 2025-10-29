import json
from user import User
from video import Video

DATA_FILE = "atok_app/data.json"

class AtokApp:
    def __init__(self, data_file=DATA_FILE):
        self.users = []
        self.videos = []
        self.data_file = data_file
        self.load_data()

    def load_data(self):
        try:
            with open(self.data_file, "r") as f:
                data = json.load(f)
                users_data = data.get("users", [])
                self.users = [User.from_dict(d) for d in users_data]
                self.videos = [Video.from_dict(v, self.users) for v in data.get("videos", [])]

                # Associate videos with users
                for user_data in users_data:
                    user = self.get_user(user_data['username'])
                    if user:
                        user.videos = [v for v in self.videos if v.id in user_data.get('videos', [])]

        except FileNotFoundError:
            pass

    def save_data(self):
        with open(self.data_file, "w") as f:
            json.dump({
                "users": [user.to_dict() for user in self.users],
                "videos": [video.to_dict() for video in self.videos]
            }, f, indent=4)

    def create_user(self, username):
        if any(user.username == username for user in self.users):
            return None
        user = User(username)
        self.users.append(user)
        self.save_data()
        return user

    def get_user(self, username):
        for user in self.users:
            if user.username == username:
                return user
        return None

    def create_video(self, title, author_username):
        author = self.get_user(author_username)
        if not author:
            return None
        video = Video(title, author)
        self.videos.append(video)
        author.videos.append(video)
        self.save_data()
        return video

    def get_all_videos(self):
        return self.videos

    def like_video(self, video_id):
        for video in self.videos:
            if video.id == video_id:
                video.likes += 1
                self.save_data()
                return video
        return None
