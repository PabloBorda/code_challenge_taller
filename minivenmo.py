from model.user import User

class MiniVenmo:


    def __init__(self):
        self.users = {}
        self.transactions = []

    def create_user(self, user_id, name, balance=0):
        self.users[user_id] = {'name': name, 'balance': balance}

    def send_money(self, from_user, to_user, amount):
        if from_user in self.users and to_user in self.users:
            if self.users[from_user]['balance'] >= amount:
                self.users[from_user]['balance'] -= amount
                self.users[to_user]['balance'] += amount
                self.transactions.append({'from': from_user, 'to': to_user, 'amount': amount})
                return True
        return False

    def get_balance(self, user_id):
        if user_id in self.users:
            return self.users[user_id]['balance']
        return None
    
    def render_feed(self, user_id):
        activity = [t for t in self.transactions if t['from'] == user_id or t['to'] == user_id]
        return activity
    



if __name__ == "__main__":    
    app = MiniVenmo()
    print("Welcome to MiniVenmo!")