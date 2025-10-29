import unittest
import os
import sys

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from app import AtokApp, DATA_FILE
from user import User
from video import Video

class TestAtokApp(unittest.TestCase):

    def setUp(self):
        self.test_data_file = "atok_app/tests/test_data.json"
        self.app = AtokApp(data_file=self.test_data_file)
        self.app.users = []
        self.app.videos = []

    def tearDown(self):
        if os.path.exists(self.test_data_file):
            os.remove(self.test_data_file)

    def test_create_user(self):
        user = self.app.create_user("testuser")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "testuser")
        self.assertEqual(len(self.app.users), 1)

        # Test creating a user with an existing username
        user2 = self.app.create_user("testuser")
        self.assertIsNone(user2)
        self.assertEqual(len(self.app.users), 1)

    def test_create_video(self):
        user = self.app.create_user("testuser")
        video = self.app.create_video("Test Video", "testuser")
        self.assertIsNotNone(video)
        self.assertEqual(video.title, "Test Video")
        self.assertEqual(video.author.username, "testuser")
        self.assertEqual(len(self.app.videos), 1)
        self.assertEqual(len(user.videos), 1)

        # Test creating a video with a non-existent user
        video2 = self.app.create_video("Test Video 2", "nonexistentuser")
        self.assertIsNone(video2)
        self.assertEqual(len(self.app.videos), 1)

    def test_get_all_videos(self):
        self.app.create_user("testuser")
        self.app.create_video("Test Video 1", "testuser")
        self.app.create_video("Test Video 2", "testuser")

        videos = self.app.get_all_videos()
        self.assertEqual(len(videos), 2)

    def test_like_video(self):
        self.app.create_user("testuser")
        video = self.app.create_video("Test Video", "testuser")

        liked_video = self.app.like_video(video.id)
        self.assertIsNotNone(liked_video)
        self.assertEqual(liked_video.likes, 1)

        # Test liking a non-existent video
        liked_video_2 = self.app.like_video("nonexistentid")
        self.assertIsNone(liked_video_2)

if __name__ == '__main__':
    unittest.main()
