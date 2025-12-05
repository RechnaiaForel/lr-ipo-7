# Король Вариант 2
import json

filename = "flowers.json"

# Загрузка данных из файла
def load_records():
    try:
        with open(r"C:\Users\Dmitry\Desktop\lr.ipo\lr-ipo-7\task_3\flowers.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return []

# Сохранение данных в файл
def save_records(records):
    with open(r"C:\Users\Dmitry\Desktop\lr.ipo\lr-ipo-7\task_3\flowers.json", "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

# Показать все записи
def show_all(records):
    if not records:
        print("Записей нет")
        return
    for i, rec in enumerate(records, 1):
        print(f"{i}. id={rec['id']}, {rec['name']}, {rec['latin_name']}, цена={rec['price']}")

# Поиск по id
def search(records):
    id_search = input("Введите id: ")
    for rec in records:
        if str(rec["id"]) == id_search:
            print(f"Найдено: {rec}")
            return
    print("Не найдено")

# Добавить запись
def add(records):
    try:
        new_id = int(input("id: "))
        new_name = input("Название: ")
        new_latin = input("Латинское название: ")
        new_price = float(input("Цена: "))
        
        # Проверка: id уже существует?
        for rec in records:
            if rec["id"] == new_id:
                print("Ошибка: такой id уже есть!")
                return False
        
        # Проверка: названия не пустые?
        if not new_name or not new_latin:
            print("Ошибка: названия не могут быть пустыми!")
            return False
        
        records.append({
            "id": new_id,
            "name": new_name,
            "latin_name": new_latin,
            "is_red_book_flower": False,
            "price": new_price
        })
        print("Добавлено")
        return True
    except ValueError:
        print("Ошибка ввода")
        return False

# Удалить запись
def delete(records):
    id_del = input("Введите id для удаления: ")
    for i, rec in enumerate(records):
        if str(rec["id"]) == id_del:
            records.pop(i)
            print("Удалено")
            return True
    print("Не найдено")
    return False

# Главная программа
def main():
    records = load_records()
    count = 0
    
    while True:
        print("\nМеню:")
        print("1. Все записи")
        print("2. Поиск")
        print("3. Добавить")
        print("4. Удалить")
        print("5. Выход")
        
        choice = input("Выбор: ")
        
        if choice == "1":
            show_all(records)
        elif choice == "2":
            search(records)
        elif choice == "3":
            if add(records):
                save_records(records)
                count += 1
        elif choice == "4":
            if delete(records):
                save_records(records)
                count += 1
        elif choice == "5":
            print(f"Операций: {count}")
            break
        else:
            print("Неверный выбор")

if __name__ == "__main__":
    main()
