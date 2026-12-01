import random
import datetime
from categorize import merchants
from csv_io import write_transactions, load_transactions
from models import Transaction
from import_statement import import_statement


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
    print("Хотите сгенерировать синтетические транзакции или загрузить реальную выписку?\n"
          "Генерация - 1\n"
          "Загрузка - 2\n"
          "Завершить программу - 0\n"
          "Ваш выбор?:")
    answer = input()
    while answer != '0':
        if answer == '1':
            n, seed, new_path, rules = input("Введите кол-во генерируемых транзакций, "
                                               "seed, новый путь к файлу и правила категоризации"
                                                      " (fm для full match или kw для поиска по ключевым словам)"
                                                      " через пробел:\n").split()
            n, seed = int(n), int(seed)
            write_transactions([i.to_dict() for i in generate_transactions(n, seed)], new_path)
            transactions, errors, coverage, categorized, top_10 = load_transactions(new_path, rules)
            print("Транзакции:", [i.to_dict() for i in transactions])

            break
        elif answer == '2':
            input_path, output_path, rules = map(int, input("Введите исходный путь к файлу, новый путь и правила"
                                                            " категоризации (fm для full match или kw для поиска по"
                                                            " ключевым словам) через пробел:\n").split())
            import_statement(input_path, output_path, rules)
            break
        else:
            print("Некорректный ввод, попробуйте снова.")
            answer = input()
    else:
        print("Программа завершена.")
