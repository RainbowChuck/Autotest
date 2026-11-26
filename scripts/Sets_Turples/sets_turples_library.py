def book_list_view(library):
    if library:
        print("Список книг:")
        for title in library:
            print(title)
    else:
        print("Книг нет")


def add_book_ui(library):
    title = input("Название: ").strip()
    author = input("Автор: ").strip()

    if not title or not author:
        print("Название и автор не могут быть пустыми")
        return

    try:
        year = int(input("Год: "))
    except ValueError:
        print("Год должен быть целым числом")
        return

    add_book(library, title, author, year)


def add_book(library, title, author, year):
    if title in library:
        answer = input(
            f"[add_book]: Книга '{title}' уже существует. "
            "Хотите обновить данные? Y/N: "
        ).upper()

        if answer != "Y":
            return

        answer = input(
            "Что изменить: название, автор, год, наличие? "
        ).lower()

        match answer:
            case "автор":
                author = input("Введите автора: ").strip()
                library[title]["author"] = author
                print("Автор изменён на:", author)

            case "название":
                new_title = input("Введите новое название: ").strip()

                if new_title in library:
                    print("Книга с таким названием уже существует")
                    return

                library[new_title] = library.pop(title)
                print("Название изменено на:", new_title)

            case "год":
                try:
                    year = int(input("Введите год: "))
                except ValueError:
                    print("Год может быть только целым числом")
                    return
                library[title]["released"] = year
                print("Год изменён на:", year)

            case "наличие":
                answer = input("В наличии? Y/N: ").strip().upper()

                if answer not in ("Y", "N"):
                    print("Некорректный статус")
                    return

                library[title]["in_stock"] = answer == "Y"
                print("Статус наличия обновлён")

            case _:
                print("Неизвестное действие")

        return

    library[title] = {
        "author": author,
        "released": year,
        "in_stock": None
    }

    print(f"[add_book]: Добавлена книга '{title}'")


def remove_book_ui(library):
    book_list_view(library)
    title = input("Какую книгу удалить? ").strip()

    remove_book(library, title)


def remove_book(library, title):
    if not isinstance(title, str):
        print("Название книги должно быть строкой")
        return

    if title not in library:
        print("Нет такой книги")
        return
    library.pop(title)

    print(f"[remove_book]: Удалена книга '{title}'")


def issue_book_ui(library):
    book_list_view(library)
    title = input("Какую книгу выдать? ")
    issue_book(library, title)


def issue_book(library, title):
    if not isinstance(title, str):
        print("Название книги должно быть строкой")
        return

    if title in library and library[title]["in_stock"] is True:
        library[title]["in_stock"] = False
        print(f"The book {title} successfully issued")
    elif title in library and library[title]["in_stock"] is None:
        print("This book is unavailable to burry, please try again later")
    elif title in library and library[title]["in_stock"] is False:
        print("This book is already issued")
    else:
        print("Нет такой книги")


def return_book_ui(library):
    book_list_view(library)
    title = input("Какую книгу вернуть? ")
    return_book(library, title)


def return_book(library, title):
    if not isinstance(title, str):
        print("Название книги должно быть строкой")
        return

    if title in library:
        match library[title]["in_stock"]:
            case True:
                print("Книга уже в библиотеке")
            case False:
                library[title]["in_stock"] = True
                print(f"The book {title} successfully returned")
            case None:
                print("This book is unavailable to burry, please try again later")
    else:
        print("Нет такой книги")


def find_book_ui(library):
    book_list_view(library)
    title = input("Какую книгу найти? ")
    find_book(library, title)


def find_book(library, title):
    if not isinstance(title, str):
        print("Название книги должно быть строкой")
        return
    if title in library:
        print(f"[find_book]: Book found: {title}"
              f", written by {library[title]['author']}"
              f" in {library[title]['released']},")
    else:
        print(f"The book '{title}' is not found")
        return

    match library[title]["in_stock"]:
        case True:
            print("Книга доступна")
        case False:
            print("Книга выдана")
        case None:
            print("Книга в библиотеке, но её статус не определен")


def program_end(library):
    print(f"Programmed in library {library} ended its work")
    return False


def user_interface(library):
    menu_options = {"1": ("Find Book", find_book_ui),
                    "2" : ("Return Book", return_book_ui),
                    "3": ("Issue Book", issue_book_ui),
                    "4" : ("Remove Book", remove_book_ui),
                    "5" : ("Add Book", add_book_ui),
                    "6" : ("Show Books", book_list_view),
                    "7" : ("Quit", program_end)}
    while True:
        for key, (name, _) in menu_options.items():
            print(f"{key}: {name}")

        choice = input("Please select an option: ")

        if choice in menu_options:
            if menu_options[choice][1](library) is False:
                break



library = {"The Silmarillion" : {"author": "John R.R. Tolkien",
                                 "released": 1977,
                                 "in_stock": True}}

user_interface(library)

# library_empty = {}
#
# book_list_view(library)
# book_list_view(library_empty)
#
# add_book(library, "Name", "Me", 1999)
#
# book_list_view(library)
#
# remove_book(library, "Name")
#
# book_list_view(library)
#
# issue_book(library, "The Silmarillion")
# issue_book(library, "The Silmarillion")
# issue_book(library, "Name")
# return_book(library, "The Silmarillion")
#
# find_book(library, "The Silmarillion")
# find_book(library, "Name")
