from csv import DictWriter, DictReader
import datetime
from categorize import Categorizer
from models import Transaction
from collections import Counter


def write_transactions(file_path, new_path):
    with open(new_path, 'w', encoding='utf-8', newline='') as csvfile:
        writer = DictWriter(csvfile, fieldnames=["date", "merchant", "amount", "category"])
        writer.writeheader()
        writer.writerows(file_path)


def load_transactions(path, rules):
    with open(path, 'r', encoding='utf-8', newline='') as file:
        reader = DictReader(file)
        n = 0
        categorized = 0
        uncategorized_merchants = []
        transactions = []
        errors = []
        c = Categorizer(rules)
        for row in reader:
            n += 1
            if len([1 for i in row if row[i]]) != 4:
                errors.append(f"Ошибка в строке {n}: пустое поле.")
                continue
            if list(row.keys()) != ["date", "merchant", "amount", "category"]:
                errors.append(f"Ошибка в строке {n}: некорректная структура CSV.")
                continue

            try:
                d = row['date'].split('-')
                if not(len(d) == 3 and len(d[0]) == 4 and len(d[1]) == len(d[2]) == 2):
                    raise ValueError
                d = list(map(int, d))
                datetime.date(d[0], d[1], d[2])
            except ValueError:
                errors.append(f"Ошибка в строке {n}: некорректная дата.")
                continue

            try:
                row["amount"] = int(row["amount"])
            except ValueError:
                errors.append(f"Ошибка в строке {n}: сумма не является числом.")
                continue
            else:
                if row["amount"] <= 0:
                    errors.append(f"Ошибка в строке {n}: сумма не положительна.")
                    continue

            transaction = Transaction(*row.values())
            category = c.categorize(transaction)
            if category != "Прочее":
                categorized += 1
            else:
                uncategorized_merchants.append(row["merchant"])
            transaction.category = category

            transactions.append(transaction)

        top_10 = Counter(uncategorized_merchants).most_common(10)
        try:
            coverage = round(categorized / len(transactions) * 100, 2)
        except ZeroDivisionError:
            coverage = 0


        return transactions, errors, coverage, categorized, top_10