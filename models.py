class Transaction:
    def __init__(self, date:str, merchant:str, amount:int|float, category = "Прочее"):
        self.date = date
        self.merchant = merchant
        self.amount = amount
        self.category = category

    def to_dict(self):
        return {'date': self.date, 'merchant': self.merchant, 'amount': self.amount, 'category': self.category}