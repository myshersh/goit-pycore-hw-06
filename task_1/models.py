# Завдання з home work 6 додане як окремий модуль - models.py. Це дозволяє ізолювати моделі даних від логіки обробки команд з консолі.
# Інтеграція з ботом буде в наступному завданні.
from collections import UserDict

class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)

# Клас для зберігання імені контакту.
class Name(Field):
    pass

# Клас для зберігання номера телефону. Має валідацію формату (10 цифр).
class Phone(Field):
    def __init__(self, value):
        if not value.isdigit() or len(value) != 10:
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

# Клас для зберігання інформації про контакт, включно з іменем та списком телефонів. 
# Містить методі маніпуляцій з записами, в класі задане поле name та атрибут phones
class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    # Метод який дозволяє додавати номер. phone_number передається як аргумент методу а
    # не доданий як поле класу щоб зберігати килька номерів в phones а не тільки один при ініціалізації обʼєкту Record
    def add_phone(self, phone_number):
        self.phones.append(Phone(phone_number))

    # Видаляємо номер телефону якщо він співпажає з існуючим в списку phones, якщо після проходження по всім елементам 
    # списку співпадінь не знайдено то кидаємо ексепшн
    def remove_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                self.phones.remove(phone)
                return
        raise ValueError(f"Phone {phone_number} not found.")

    # Оновлюємо номер телефону знаходячи його індекс по списку номерів для того щоб замінити по індексу а не по номеру.
    # Це дозволяє не змінювати порядок номерів на відміну від phones.append який би додав оновлений номер в кінець списку
    # після видалення
    def edit_phone(self, old_phone, new_phone):
        for index, phone in enumerate(self.phones):
            if phone.value == old_phone:
                self.phones[index] = Phone(new_phone)
                return
        raise ValueError(f"Phone {old_phone} not found.")

    # Повертаємо номер телефону якщо він є в списку
    def find_phone(self, phone_number):
        for phone in self.phones:
            if phone.value == phone_number:
                return phone
        return None

    def __str__(self):
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"

class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]

#Приклад
if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")
