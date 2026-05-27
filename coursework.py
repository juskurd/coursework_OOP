from tkinter import * # Імпорт бібліотеки tkinter для створення графічного інтерфейсу

class Address: # Клас для збереження інформації про адресу організації

    def __init__(self, country, region, city, street, post_index): # Конструктор класу
        self.country = country
        self.region = region
        self.city = city
        self.street = street
        self.post_index = post_index

    def change_country(self, new_country): # Метод для зміни країни
        self.country = new_country

    def change_region(self, new_region):# Метод для зміни області
        self.region = new_region

    def change_city(self, new_city): # Метод для зміни міста
        self.city = new_city

    def change_street(self, new_street): # Метод для зміни назви вулиці
        self.street = new_street

    def change_post_index(self, new_post_index): # Метод для зміни поштового індексу
        self.post_index = new_post_index

    def get_info(self): # Метод для виведення інформації про адресу
        print("Країна:", self.country, "Область:", self.region, "Місто:", self.city, "Вулиця:", self.street, "Поштовий індекс:", self.post_index,)

class Org: # Клас для збереження інформації про організацію

    def __init__(self, name, org_address): # Конструктор класу
        self.name = name
        self.org_address = org_address

    def change_name(self, new_name): # Метод для зміни назви організації
        self.name = new_name

    def get_info_org(self): # Метод для виведення повної інформації про організацію
        print("Організація:", self.name)
        self.org_address.get_info() # Виведення адреси організації


organizations = [] # Список для збереження всіх організацій

# Налаштування головного вікна програми
root = Tk()
root.title("Курсова робота")
root.geometry("800x800")


def show_org(): # Функція для відображення списку організацій
    txt_output.delete("1.0", END) # Очищення поля виводу перед оновленням списку

    if not organizations: # Перевірка на наявність організацій у списку
        txt_output.insert(END, "Список порожній")
    else:
        for index, org in enumerate(organizations): # Перебір списку організацій із виведенням індексу
            info = (
                f"Індекс: {index}. "
                f"Організація: {org.name}, "
                f"Країна: {org.org_address.country}, "
                f"Область: {org.org_address.region}, "
                f"Місто: {org.org_address.city}, "
                f"Вулиця: {org.org_address.street}, "
                f"Поштовий індекс: {org.org_address.post_index}\n"
            )
            txt_output.insert(END, info) # Виведення інформації у текстове поле


def add_org(): # Функція для додавання нової організації
    try:
        # Отримання даних із полів введення
        name = entry_name.get()
        country = entry_country.get()
        region = entry_region.get()
        city = entry_city.get()
        street = entry_street.get()
        post_index = entry_post_index.get()

        # Створення об’єкта адреси
        org_address = Address(country, region, city, street, post_index)

        # Створення об’єкта організації
        new_org = Org(name, org_address)

        # Додавання організації до списку
        organizations.append(new_org)

        result_label["text"] = f"Організацію {name} додано"
        show_org() # Оновлення списку організацій
        clear_entries() # Очищення полів введення
    except:
        result_label["text"] = "Помилка під час додавання" # На випадок виникнення помилки


def delete_org(): # Функція для видалення організації за індексом
    try:
        # Отримання індексу організації
        index = int(entry_del.get())

        # Видалення організації зі списку
        organizations.pop(index)

        # Виведення результату дії
        result_label["text"] = f"Організацію {index} видалено"

        # Оновлення списку організацій
        show_org()

        # Очищення полів введення
        clear_entries()

    except:

        # На випадок, якщо користувач ввів некоректний індекс
        result_label["text"] = "Помилка! Перевірте індекс"


def change_info(): # Функція для редагування інформації про організацію
    try:

        # Отримання індексу організації
        index = int(entry_del.get())

        # Змінна, завдяки якій є можливість звернутись до списку організацій
        org = organizations[index]

        # Перевірка на наявність введених даних

        new_name = entry_name.get()
        if new_name:
            org.change_name(new_name)

        new_country = entry_country.get()
        if new_country:
            org.org_address.change_country(new_country)

        new_region = entry_region.get()
        if new_region:
            org.org_address.change_region(new_region)

        new_city = entry_city.get()
        if new_city:
            org.org_address.change_city(new_city)

        new_street = entry_street.get()
        if new_street:
            org.org_address.change_street(new_street)

        new_post_index = entry_post_index.get()
        if new_post_index:
            org.org_address.change_post_index(new_post_index)

        result_label["text"] = f"Дані організації {index} оновлено"
        show_org() # Оновлення списку
        clear_entries() # Очищення полів введення

    except:

        # На випадок, якщо користувач ввів невірний індекс
        result_label["text"] = "Помилка! Введіть правильний індекс організації"


def clear_entries(): # Функція для очищення всіх полів введення
    entry_name.delete(0, END)
    entry_country.delete(0, END)
    entry_region.delete(0, END)
    entry_city.delete(0, END)
    entry_street.delete(0, END)
    entry_post_index.delete(0, END)
    entry_del.delete(0, END)

# Створення полів введення та текстових елементів інтерфейсу
Label(root, text="Назва організації:").pack()
entry_name = Entry(root)
entry_name.pack()

Label(root, text="Країна:").pack()
entry_country = Entry(root)
entry_country.pack()

Label(root, text="Область:").pack()
entry_region = Entry(root)
entry_region.pack()

Label(root, text="Місто:").pack()
entry_city = Entry(root)
entry_city.pack()

Label(root, text="Вулиця:").pack()
entry_street = Entry(root)
entry_street.pack()

Label(root, text="Поштовий індекс:").pack()
entry_post_index = Entry(root)
entry_post_index.pack()

Label(root, text="--- Видалення/Редагування (введіть індекс) ---").pack(pady=(20, 0))
entry_del = Entry(root)
entry_del.pack()

result_label = Label(root, text="Статус: готово до роботи", fg="blue")
result_label.pack(pady=10)

# Створення кнопок керування
Button(root, text="Додати", command=add_org).pack()
Button(root, text="Видалити", command=delete_org).pack()
Button(root, text="Редагувати", command=change_info).pack()

# Багаторядкове текстове поле для виведення списку організацій
txt_output = Text(root, height=10)
txt_output.pack(pady=15)

root.mainloop()# Запуск головного циклу програми