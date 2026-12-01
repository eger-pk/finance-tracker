import random
import datetime
from categorize import merchants
from csv_io import write_transactions, load_transactions
from models import Transaction


def generate_date(rng, min_date = datetime.date(2000, 1, 1),
                  max_date = datetime.datetime.now().date()):
    delta = max_date - min_date
    rdays = rng.randint(0, delta.days)
    return min_date + datetime.timedelta(days=rdays)


def generate_transactions(n, seed):
    r = random.Random(seed)
    transactions = []
    for x in range(n):
        i = Transaction(f"{generate_date(r)}", f"{r.choice(list(merchants.keys()))}",
             r.randint(1, 999999))
        i.category = merchants[i.merchant]
        transactions.append(i)
    return transactions


if __name__ == "__main__":
    n, seed = map(int, input().split())
    write_transactions([i.to_dict() for i in generate_transactions(n, seed)], "transactions.csv")
    print(load_transactions("tests/test_transactions.csv", 'kw'))