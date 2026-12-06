
from main import generate_transactions
from csv_io import write_transactions, load_transactions
from import_statement import import_statement
from models import Transaction
from categorize import Categorizer

def test_generate_transactions():
    first = [i.to_dict() for i in generate_transactions(3, 1)]
    second = [i.to_dict() for i in generate_transactions(3, 1)]

    assert first == second
    assert len(first) == 3


def test_full_cycle_csv(tmp_path):
    file_path = tmp_path/"tmp_csv.csv"
    original = [i.to_dict() for i in generate_transactions(5, 1)]
    write_transactions(original, file_path)
    loaded, errors = [i.to_dict() for i in load_transactions(file_path, 'fm')[0]], load_transactions(file_path, 'fm')[1]
    assert original == loaded
    assert not errors


def test_csv1(tmp_path):
    new_path = tmp_path / "csvfile.csv"
    old_csv = [{"date": "2026-11-23", "merchant": "Пятёрочка", "amount": 1, "category": "t"},
               {"date": "2026-11-", "merchant": "Покупка WB", "amount": 1, "category": "t"},
               {"date": "2026-11-23", "merchant": "Неизвестный магазин", "amount": 1, "category": ""},
               {"date": "2026-11-23", "merchant": "Ozon", "amount": "abc", "category": ""}]
    write_transactions(old_csv, new_path)
    loaded, errors = (load_transactions(new_path, 'fm')[0],
                      load_transactions(new_path, 'fm')[1])
    assert len(loaded) == 1
    assert len(errors) == 3


def test_categorize():
    assert Categorizer('kw').categorize(
        Transaction("2026-11-23", "пятёрочка", 1)) == "Продукты"
    assert Categorizer('kw').categorize(
        Transaction("2026-11-23", "Покупка WB", 1)) == "Покупки"
    assert Categorizer('fm').categorize(
        Transaction("2026-11-23", "Неизвестный магазин", 1)) == "Прочее"
    assert Categorizer('fm').categorize(
        Transaction("2026-11-23", "Покупка WB", 1)) == "Прочее"
    assert Categorizer('kw').categorize(
        Transaction("2026-11-23", "Кино Мак", 1)) == "Развлечения"


def test_coverage(tmp_path):
    new_path = tmp_path/"csvfile.csv"
    old_csv = [{"date": "2026-11-23", "merchant": "Пятёрочка", "amount": 1, "category": "t"},
               {"date": "2026-11-23", "merchant": "Покупка WB", "amount": 1, "category": "t"},
               {"date": "2026-11-23", "merchant": "Неизвестный магазин", "amount": 1, "category": "t"},
               {"date": "2026-11-23", "merchant": "Ozon", "amount": "abc", "category": ""}]
    write_transactions(old_csv, new_path)
    transactions, errors, coverage, categorized, top_10 = load_transactions(new_path, 'kw')
    assert len(transactions) == 3
    assert len(errors) == 1
    assert categorized == 2
    assert len(transactions) - categorized == 1
    assert coverage == 66.67
    assert transactions[0].category == "Продукты"
    assert transactions[1].category == "Покупки"
    assert transactions[2].category == "Прочее"


def test_empty_csv(tmp_path):
    new_path = tmp_path/"csv_file.csv"
    old_csv = []
    write_transactions(old_csv, new_path)
    transactions, errors, coverage, categorized, top_10 = load_transactions(new_path, 'kw')
    assert len(transactions) == 0
    assert len(errors) == 0
    assert coverage == 0

def test_top_merchants(tmp_path):
    new_path = tmp_path / "transactions.csv"

    merchants = [
        ("Мерчант Альфа", 4),
        ("Мерчант Бета", 2),
        ("Мерчант Гамма", 1),
        ("Мерчант Дельта", 1),
        ("Мерчант Эпсилон", 1),
        ("Мерчант Дзета", 1),
        ("Мерчант Эта", 1),
        ("Мерчант Тета", 1),
        ("Мерчант Йота", 1),
        ("Мерчант Каппа", 1),
        ("Ozon", 1)
    ]

    old_csv = []

    for merchant, count in merchants:
        for i in range(count):
            old_csv.append({
                "date": "2026-11-23",
                "merchant": merchant,
                "amount": 1,
                "category": "t"
            })

    write_transactions(old_csv, new_path)

    top_10 = load_transactions(new_path, "kw")[4]

    expected_top_10 = [
        ("Мерчант Альфа", 4),
        ("Мерчант Бета", 2),
        ("Мерчант Гамма", 1),
        ("Мерчант Дельта", 1),
        ("Мерчант Эпсилон", 1),
        ("Мерчант Дзета", 1),
        ("Мерчант Эта", 1),
        ("Мерчант Тета", 1),
        ("Мерчант Йота", 1),
        ("Мерчант Каппа", 1)
    ]

    assert expected_top_10 == top_10
    assert "Ozon" not in [i[0] for i in top_10]

def test_class_transaction1():
    assert (Transaction('2026-12-01', 'Пятерочка', 200).to_dict() ==
            {'date': '2026-12-01', 'merchant': 'Пятерочка', 'amount': 200, 'category': 'Прочее'})

def test_class_categorizer():
    assert (Categorizer('fm').categorize
            (Transaction('2026-12-01', 'Пятёрочка', 200))) == 'Продукты'
    assert (Categorizer('kw').categorize
            (Transaction('2026-12-01', 'мак', 200))) == 'Рестораны'
    assert (Categorizer('fm').categorize
            (Transaction('2026-12-01', 'Пят', 200))) == 'Прочее'

def test_csv2(tmp_path):
    fp = tmp_path / "test_csv.csv"
    tr = Transaction('2026-12-01', 'Пятёрочка', 200, 'Продукты')
    write_transactions([tr.to_dict()], fp)
    res = load_transactions(fp, 'fm')
    assert [i.to_dict() for i in res[0]] == [tr.to_dict()]
    assert res[2] == 100

def test_import(tmp_path):
    fp = tmp_path / "test_csv.csv"
    tr = {'date': '2026-12-01', 'merchant': 'Пятёрочка', 'amount': 200, 'category': 'Продукты'}
    write_transactions([tr], fp)
    assert (import_statement(fp, fp, 'fm')[0] ==
            ([{'date': '2026-12-01', 'merchant': 'Пятёрочка', 'amount': 200, 'category': 'Продукты'}]))