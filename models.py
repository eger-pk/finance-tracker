class Transaction:
    def __init__(self, date:str, merchant:str, amount:int|float, category = "Прочее"):
        self.date = date
        self.merchant = merchant
        self.amount = amount
        self.category = category

    def to_dict(self):
        return {'date': self.date, 'merchant': self.merchant, 'amount': self.amount, 'category': self.category}


if __name__ == "__models__":
    t1 = Transaction('2026-12-01', 'Пятерочка', 200)
    t2 = Transaction('2026-10-15', 'Кинотеатр', 150, 'Развлечения')
    print(t1.to_dict())
