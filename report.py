
from csv_io import load_transactions
import argparse, datetime
from collections import defaultdict

def pars():
    parser = argparse.ArgumentParser(description="Фин. отчет")

    parser.add_argument("--file", required=True)
    parser.add_argument("--month", required=True)
    parser.add_argument("--rules", choices=["fm", "kw"], default="kw")

    args = parser.parse_args()

    return args

def create_report(transactions, errors):
    expenses_by_category = defaultdict(int)
    expenses_by_merchant = defaultdict(int)
    for i in transactions:
        expenses_by_category[f"{i.category}"] += i.amount
        expenses_by_merchant[f"{i.merchant}"] += i.amount
    expenses_by_category = sorted(list(expenses_by_category.items()), key=lambda x: (-x[1], x[0]))
    expenses_by_category = ("Расходы по категориям:\n\n" +
                              "\n".join(f"{i[0]:<15} {i[1]} руб." for i in expenses_by_category))
    expenses_by_merchant = sorted(list(expenses_by_merchant.items()), key=lambda x: (-x[1], x[0]))
    if len(expenses_by_merchant) >= 5:
        k = 5
    else:
        k = None
    expenses_by_merchant = ("\n\nТоп 5 мерчантов по расходам:\n\n" +
                            "\n".join(f"{i[0]:<15} {i[1]} руб." for i in expenses_by_merchant[:k]))

    if errors:
        errors_message = (("\n\nВАЖНО! Некоторые строки не были импортированы, "
                           "их значение не были учтены при расчете.\n"
                           "(Ошибки выводятся по всем строкам файла, не только за выбранный месяц.)\n\n") +
                          "\n".join(str(i) for i in errors))
    else:
        errors_message = ""
    return expenses_by_category + expenses_by_merchant + errors_message


def main():
    args = pars()
    try:
        file = args.file
        month = datetime.datetime.strptime(args.month, "%Y-%m").strftime("%Y-%m")
        rules = args.rules
    except ValueError as e:
        return str(e)
    try:
        transactions, errors = load_transactions(file, rules)[:2]
        transactions = [i for i in transactions
                        if datetime.datetime.strptime(i.date, "%Y-%m-%d").strftime("%Y-%m") == month]
    except FileNotFoundError:
        return "Файл не найден"


    if transactions:
        return create_report(transactions, errors)
    else:
        return ("Произошла ошибка. Возможные причины:\n"
                "- Файл пустой.\n"
                "- Не удалось импортировать ни одну транзакцию.\n"
                "- Нет транзакций за выбранный месяц.")


if __name__ == "__main__":
    print(main())