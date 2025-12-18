documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
    '1': ['2207 876234', '11-2'],
    '2': ['10006'],
    '3': []
}

def find_owner(doc_number):
    """Поиск владельца по номеру документа"""
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None

def find_shelf(doc_number):
    """Поиск полки по номеру документа"""
    for shelf, docs in directories.items():
        if doc_number in docs:
            return shelf
    return None

def command_p():
    """Обработка команды p"""
    doc_number = input("Введите номер документа: ")
    owner = find_owner(doc_number)
    if owner:
        print("Владелец документа:", owner)
    else:
        print("Документ с номером", doc_number, "не найден")


def command_s():
    """Обработка команды s"""
    doc_number = input("Введите номер документа: ")
    shelf = find_shelf(doc_number)
    if shelf:
        print(f"Документ хранится на полке №{shelf}")
    else:
        print("Документ с номером", doc_number, "не найден")

print("p - поиск владельца, s - поиск полки, q - завершение работы")

while True:
    command = input("\nВведите команду: ").strip().lower()
    if command == 'p':
        command_p()
    elif command == 's':
        command_s()
    elif command == 'q':
        print("Работа завершена")
        break
    else:
        print("Команда не существует")
