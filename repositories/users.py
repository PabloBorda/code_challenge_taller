from model.user import User

class UsersRepository:


    def __init__(self):
        self.users_collection = []

    def get_user_by_id(self, user_id):
        return self.users_collection[user_id]

    def create_user(self, username, email):
        my_user = User(len(self.users_collection), username, email)
        self.users_collection.append(my_user)
        return my_user

    def update_user_email(self, user_id, new_email):
        self.users_collection[user_id].email = new_email
        return self.users_collection[user_id]

    def delete_user(self, user_id):
        self.users_collection.remove(user_id)

    def user_count(self):
        return len(self.users_collection)