class Payment:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def process_payment(self,):
        # Simulate payment processing logic
        print(f"Processing payment of {self.amount} {self.currency} via {self.method}")
        return True