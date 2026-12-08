FILE = "books.txt"


def load():
    books = []
    try:
        f = open(FILE, "r", encoding="UTF-8")
        lines = f.readlines()
        f.close()
    except FileNotFoundError:
        f = open(FILE, "w", encoding="UTF-8")
        f.close()
        return books

    for line in lines:
        line = line.strip()
        if line == "":
            continue
        parts = line.split(";")
        books.append(parts)
    return books


def save(books):
    f = open(FILE, "w", encoding="UTF-8")
    for b in books:
        f.write(";".join(b) + "\n")
    f.close()


def find(books, bid):
    for b in books:
        if b[0] == bid:
            return b
    return None


def show(b):
    free = int(b[4]) - int(b[5])
    print("  ID: {} | «{}» | {} | {} г. | всего: {} | выдано: {} | свободно: {}".format(
        b[0], b[1], b[2], b[3], b[4], b[5], free
    ))


def show_all(books):
    print("Каталог книг:")
    if len(books) == 0:
        print("Каталог пуст.")
        return
    for b in books:
        show(b)
    print("Всего наименований:", len(books))


def add_book(books):
    print("Добавление книги")
    max_id = 0
    for b in books:
        if int(b[0]) > max_id:
            max_id = int(b[0])
    nid = str(max_id + 1)

    title = input("Название: ").strip()
    author = input("Автор: ").strip()
    year = input("Год: ").strip()
    total = input("Всего экземпляров: ").strip()

    books.append([nid, title, author, year, total, "0"])
    save(books)
    print("Книга добавлена (ID {}).".format(nid))


def search_books(books):
    print("Поиск")
    q = input("Фрагмент названия или автора: ").strip().lower()
    if q == "":
        print("Пустой запрос.")
        return
    found = 0
    for b in books:
        if q in b[1].lower() or q in b[2].lower():
            show(b)
            found += 1
    if found == 0:
        print("Ничего не найдено.")
    else:
        print("Найдено:", found)


def edit_book(books):
    print("Изменение книги")
    bid = input("ID книги: ").strip()
    b = find(books, bid)
    if b is None:
        print("Книга с таким ID не найдена.")
        return

    print("Текущие данные:")
    show(b)
    print("(Enter — оставить без изменений)")

    v = input("Название [{}]: ".format(b[1])).strip()
    if v != "":
        b[1] = v

    v = input("Автор [{}]: ".format(b[2])).strip()
    if v != "":
        b[2] = v

    v = input("Год [{}]: ".format(b[3])).strip()
    if v != "":
        b[3] = v

    v = input("Всего экземпляров [{}]: ".format(b[4])).strip()
    if v != "":
        if int(v) < int(b[5]):
            print("Нельзя: всего меньше, чем выдано ({}).".format(b[5]))
        else:
            b[4] = v

    save(books)
    print("Данные обновлены.")


def delete_book(books):
    print("Удаление книги")
    bid = input("ID книги: ").strip()
    b = find(books, bid)
    if b is None:
        print("Книга с таким ID не найдена.")
        return
    print("Удаляется:")
    show(b)
    if int(b[5]) > 0:
        print("Внимание: на руках {} экз.".format(b[5]))
    confirm = input("Удалить? (y/n): ").strip().lower()
    if confirm == "y":
        books.remove(b)
        save(books)
        print("Книга удалена.")
    else:
        print("Отменено.")


def issue_books(books):
    print("Выдача экземпляров")
    bid = input("ID книги: ").strip()
    b = find(books, bid)
    if b is None:
        print("Книга с таким ID не найдена.")
        return
    free = int(b[4]) - int(b[5])
    print("Свободно:", free)
    if free == 0:
        print("Нет свободных экземпляров.")
        return
    n = int(input("Сколько выдать: ").strip())
    if n > free:
        print("Недостаточно свободных экземпляров.")
        return
    b[5] = str(int(b[5]) + n)
    save(books)
    print("Выдано {} экз. Осталось свободно: {}.".format(n, int(b[4]) - int(b[5])))


def return_books(books):
    print("Возврат экземпляров")
    bid = input("ID книги: ").strip()
    b = find(books, bid)
    if b is None:
        print("Книга с таким ID не найдена.")
        return
    print("Выдано сейчас:", b[5])
    if int(b[5]) == 0:
        print("Возвращать нечего.")
        return
    n = int(input("Сколько вернуть: ").strip())
    if n > int(b[5]):
        print("Нельзя вернуть больше, чем выдано.")
        return
    b[5] = str(int(b[5]) - n)
    save(books)
    print("Принято {} экз. Осталось выдано: {}.".format(n, b[5]))


def statistics(books):
    print("Статистика")
    total = 0
    issued = 0
    for b in books:
        total += int(b[4])
        issued += int(b[5])
    print("Наименований:", len(books))
    print("Всего экземпляров:", total)
    print("Выдано:", issued)
    print("Свободно:", total - issued)


def main():
    books = load()
    while True:
        print("Меню:")
        print("1. Показать все книги")
        print("2. Добавить книгу")
        print("3. Найти по фрагменту названия или автора")
        print("4. Изменить книгу")
        print("5. Удалить книгу")
        print("6. Выдать экземпляры")
        print("7. Принять возврат")
        print("8. Статистика")
        print("0. Выход")
        choice = input("Выбор: ").strip()

        if choice == "1":
            show_all(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            edit_book(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            issue_books(books)
        elif choice == "7":
            return_books(books)
        elif choice == "8":
            statistics(books)
        elif choice == "0":
            save(books)
            print("Каталог сохранён. До свидания!")
            break
        else:
            print("Неверный пункт меню.")


main()