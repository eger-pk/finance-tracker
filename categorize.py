from models import Transaction

merchants = {
    "Пятёрочка": "Продукты",
    "Магнит": "Продукты",
    "Яндекс Go": "Транспорт",
    "Метро": "Транспорт",
    "Кофейня": "Кафе",
    "Ozon": "Покупки",
    "Wildberries": "Покупки",
    "Кинотеатр": "Развлечения",
    "Вкусно и точка": "Рестораны"
}

key_words_of_merchants = {
    "Go": "Яндекс Go",
    "Кофейня": "Кофейня",
    "WB": "Wildberries",
    "Кино": "Кинотеатр",
    "Мак": "Вкусно и точка"
}

def normalize(text:str):
    return text.casefold().replace('ё', 'е')

class Categorizer:
    def __init__(self, rules:str):
        if rules not in ('fm', 'kw'):
            raise ValueError("Введите корректные правила. 'fm' для полных совпадений/"
                             "'kw' для категоризации по ключевому слову")
        self.rules = rules

    def categorize(self, transaction:Transaction):
        category = "Прочее"
        if self.rules == "fm":
            if transaction.merchant in merchants:
                category = merchants[transaction.merchant]
        elif self.rules == 'kw':
            for name, value in merchants.items():
                if normalize(name) == normalize(transaction.merchant):
                    category = value
                    break
            else:
                for i in key_words_of_merchants.keys():
                    if i.casefold() in transaction.merchant.casefold():
                        category = merchants[key_words_of_merchants[i]]
                        break
        return category
