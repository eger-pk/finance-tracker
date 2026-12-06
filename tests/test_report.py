import sys
from report import create_report, main
from models import Transaction
from csv_io import write_transactions


def test_report_categories():
    transactions = [
        Transaction("2026-11-01", "Магнит", 100, "Продукты"),
        Transaction("2026-11-02", "Пятёрочка", 200, "Продукты"),
        Transaction("2026-11-03", "Кафе", 50, "Кафе")
    ]

    result = create_report(transactions, [])

    assert "Продукты" in result
    assert "300 руб." in result
    assert "Кафе" in result
    assert "50 руб." in result


def test_report_top5():
    transactions = [
        Transaction("2026-11-01", "Альфа", 100, "Продукты"),
        Transaction("2026-11-02", "Альфа", 100, "Продукты"),
        Transaction("2026-11-03", "Бета", 180, "Продукты"),
        Transaction("2026-11-04", "Гамма", 160, "Продукты"),
        Transaction("2026-11-05", "Дельта", 140, "Продукты"),
        Transaction("2026-11-06", "Эпсилон", 120, "Продукты"),
        Transaction("2026-11-07", "Зета", 100, "Продукты")
    ]

    result = create_report(transactions, [])

    assert "Альфа" in result
    assert "Бета" in result
    assert "Гамма" in result
    assert "Дельта" in result
    assert "Эпсилон" in result
    assert "Зета" not in result


def test_report_fewer_than_five():
    transactions = [
        Transaction("2026-11-01", "Альфа", 100, "Продукты"),
        Transaction("2026-11-02", "Бета", 200, "Продукты")
    ]

    result = create_report(transactions, [])

    assert "Альфа" in result
    assert "Бета" in result


def test_report_errors():
    transactions = [
        Transaction("2026-11-01", "Магнит", 100, "Продукты")
    ]

    errors = ["Ошибка в строке 2"]

    result = create_report(transactions, errors)

    assert "ВАЖНО!" in result
    assert "Ошибка в строке 2" in result


def test_main_month_filter(tmp_path, monkeypatch):
    file_path = tmp_path / "transactions.csv"

    transactions = [
        Transaction("2026-11-01", "Магнит", 100, "Продукты").to_dict(),
        Transaction("2026-10-01", "Ozon", 500, "Покупки").to_dict()
    ]

    write_transactions(transactions, file_path)

    monkeypatch.setattr(sys, "argv", [
        "report.py",
        "--file", str(file_path),
        "--month", "2026-11"
    ])

    result = main()

    assert "Магнит" in result
    assert "Ozon" not in result


def test_main_file_not_found(tmp_path, monkeypatch):
    file_path = tmp_path / "missing.csv"

    monkeypatch.setattr(sys, "argv", [
        "report.py",
        "--file", str(file_path),
        "--month", "2026-11"
    ])

    result = main()

    assert result == "Файл не найден"


def test_main_invalid_month(monkeypatch):
    monkeypatch.setattr(sys, "argv", [
        "report.py",
        "--file", "transactions.csv",
        "--month", "2026/11"
    ])

    result = main()

    assert "does not match format" in result


def test_main_no_transactions_for_month(tmp_path, monkeypatch):
    file_path = tmp_path / "transactions.csv"

    transactions = [
        Transaction("2026-10-01", "Магнит", 100, "Продукты").to_dict()
    ]

    write_transactions(transactions, file_path)

    monkeypatch.setattr(sys, "argv", [
        "report.py",
        "--file", str(file_path),
        "--month", "2026-11"
    ])

    result = main()

    assert result == (
        "Произошла ошибка. Возможные причины:\n"
        "- Файл пустой.\n"
        "- Не удалось импортировать ни одну транзакцию.\n"
        "- Нет транзакций за выбранный месяц."
    )