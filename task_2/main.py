import json

def main():
    print("start code ...")

    # Загружаем данные из файла dump.json
    with open(r"C:\Users\Dmitry\Desktop\lr.ipo\lr-ipo-7\task_2\dump.json", "r", encoding="utf-8") as f:
        data = json.load(f)


    # Пользователь вводит номер квалификации
    search_code = input("Введите номер квалификации: ").strip()

    # Флаг найденного результата
    found = False

    print("\n============== Результат поиска ==============")

    # Проходим по всем объектам
    for item in data:
        if item.get("model") == "data.skill":
            fields = item.get("fields", {})
            code = fields.get("code")
            name = fields.get("name")
            parent = fields.get("parent")

            # Если совпадает код
            if code == search_code:
                found = True
                # Если это специальность
                if fields.get("type") == "specialty":
                    print(f"{code} >> Специальность \"{name}\", {fields.get('category')}")
                # Если это квалификация
                elif fields.get("type") == "skill":
                    print(f"{code} >> Квалификация \"{name}\"")

    if not found:
        print("=============== Не найдено ===============")

    print("end code ...")
