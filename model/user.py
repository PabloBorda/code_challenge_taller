
class User:


    def __init__(self, user_id: int, username: str, email: str):
        self.user_id = user_id
        self.username = username
        self.email = email

    def __repr__(self):
        return f"User(user_id={self.user_id}, username='{self.username}', email='{self.email}')"
    

    def pay(self, amount: float) -> str:
        return f"User {self.username} paid {amount} units."
    

    def retrieve_activity(self) -> str:
        return f"Retrieving activity for user {self.username}."
    
    def render_feed(self) -> str:
        return f"Rendering feed for user {self.username}."
    
    def add_friend(self, friend_username: str) -> str:
        return f"User {self.username} added {friend_username} as a friend."