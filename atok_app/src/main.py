from app import AtokApp

def print_menu():
    print("\nAtok App Menu:")
    print("1. Create User")
    print("2. Create Video")
    print("3. View All Videos")
    print("4. Like Video")
    print("5. Exit")

def main():
    app = AtokApp()

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            username = input("Enter username: ")
            user = app.create_user(username)
            if user:
                print(f"User '{user.username}' created successfully.")
            else:
                print("Username already exists.")

        elif choice == "2":
            title = input("Enter video title: ")
            author_username = input("Enter author's username: ")
            video = app.create_video(title, author_username)
            if video:
                print(f"Video '{video.title}' created successfully.")
            else:
                print("Author not found.")

        elif choice == "3":
            videos = app.get_all_videos()
            if not videos:
                print("No videos found.")
            else:
                for video in videos:
                    author_username = video.author.username if video.author else "Unknown"
                    print(f"ID: {video.id}, Title: {video.title}, Author: {author_username}, Likes: {video.likes}")

        elif choice == "4":
            video_id = input("Enter video ID to like: ")
            video = app.like_video(video_id)
            if video:
                print(f"Liked video '{video.title}'. New like count: {video.likes}")
            else:
                print("Video not found.")

        elif choice == "5":
            print("Exiting Atok App.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
