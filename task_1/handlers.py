#Порівняно з попередньою реалізацією бота, тільки в цьому модулі відбулися наступні зміни:
# 1 - доданий декоратор error_handler для всіх функцій
# 2 - (name, phone = args) замість (name, phone = args[0], args[1]) щоб повернути ValueError замість IndexError коли крім команди нічого не ввели або ввели тільки один елемент
# 3 - прибрані умови які обробляли помилки до цього
# 4 - в функції change_contact явно викликається помилка KeyError щоб обробити ситуацію коли такого імуні не існує, інакше новий контакт з таким іменем буде створений

#Декоратор який перехоплює вийнятки та повертає відповідні повідомлення
def error_handler(func):
    def errors(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Error: Please provide name and phone number."
        except IndexError:
            return "Error: Please provide a name."
        except KeyError:
            return "Error: Contact not found."
        
    return errors

#Додає новий контакт до словника.
@error_handler
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone

    return "Contact added."

#Змінює номер існуючого контакту.
@error_handler
def change_contact(args, contacts):
    name, phone = args

    if name not in contacts:
        raise KeyError
    
    contacts[name] = phone

    return "Contact updated."

#Повертає номер телефону за ім'ям.
@error_handler
def show_phone(args, contacts):
    name = args[0]

    return contacts[name]

#Повертає рядок з усіма збереженими контактами.
@error_handler
def show_all(contacts):
    if not contacts:
        return "No contacts found."
    
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    
    return "\n".join(result)