#Король Вариант 2
import json
import os

print("start code ...")

# Имя файла
filename = "flowers.json"

# Загружаем данные
if os.path.exists(filename):
    with open("flowers.json", "r", encoding="utf-8") as f:
        records = json.load(f)

else:
    records = []

operations_count = 0

while True:
    print("\nМеню:")
    print("1. Вывести все записи")
    print("2. Вывести запись по полю (id)")
    print("3. Добавить запись")
    print("4. Удалить запись по полю (id)")
    print("5. Выйти из программы")

    choice = input("Выберите пункт меню: ").strip()

    if choice == "1":
        print("\n============== Все записи ==============")
        for idx, rec in enumerate(records, start=1):
            print(f"{idx}. id: {rec['id']}, Название: {rec['name']}, "
                  f"Латинское: {rec['latin_name']}, "
                  f"Краснокнижный: {rec['is_red_book_flower']}, "
                  f"Цена: {rec['price']}")
        operations_count += 1

    elif choice == "2":
        search_id = input("Введите id: ").strip()
        found = False
        for idx, rec in enumerate(records, start=1):
            if str(rec["id"]) == search_id:
                print("\n============== Найдено ==============")
                print(f"Позиция: {idx}, Запись: {rec}")
                found = True
                operations_count += 1
                break
        if not found:
            print("\n============== Не найдено ==============")

    elif choice == "3":
        try:
            new_id = int(input("Введите id: "))
            new_name = input("Введите название цветка: ")
            new_latin = input("Введите латинское название: ")
            new_red_book = input("Краснокнижный? (True/False): ").strip().lower() == "true"
            new_price = float(input("Введите цену: "))

            records.append({
                "id": new_id,
                "name": new_name,
                "latin_name": new_latin,
                "is_red_book_flower": new_red_book,
                "price": new_price
            })

            with open(filename, "w", encoding="utf-8") as f:
                json.dump(records, f, ensure_ascii=False, indent=2)

            print("\nЗапись добавлена!")
            operations_count += 1
        except ValueError:
            print("Ошибка ввода данных!")

    elif choice == "4":
        del_id = input("Введите id для удаления: ").strip()
        found = False
        for rec in records:
            if str(rec["id"]) == del_id:
                records.remove(rec)
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(records, f, ensure_ascii=False, indent=2)
                print("\nЗапись удалена!")
                found = True
                operations_count += 1
                break
        if not found:
            print("\n============== Не найдено ==============")

    elif choice == "5":
        print(f"\nКоличество выполненных операций: {operations_count}")
        print("end code ...")
        break

    else:
        print("Неверный пункт меню, попробуйте снова.")
