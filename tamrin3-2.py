class Address:
    def __init__(self, city, street, number):
        self.city = city
        self.street = street
        self.number = number

    def __str__(self):
        return f"{self.number}, {self.street}, {self.city}"


class Person:
    def __init__(self, id, first_name, last_name, phone, email):
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone
        self.email = email

    def __str__(self):
        return f"{self.first_name} {self.last_name}, Phone: {self.phone}, Email: {self.email}"


class Contact:
    def __init__(self, person, address):
        self.person = person
        self.address = address

    def __str__(self):
        return f"{self.person}\nAddress: {self.address}"


class PhoneBook:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, contact):
        if contact.person.phone in self.contacts:
            print("Contact with this phone number already exists.")
            return False
        self.contacts[contact.person.phone] = contact
        print("Contact added successfully.")
        return True

    def search_customer(self, identifier):
        """
        جستجوی مخاطب بر اساس نام، نام خانوادگی (به صورت substring، بدون
        حساسیت به بزرگی/کوچکی حروف) یا شماره تلفن دقیق.

        خروجی:
            یک شیء Contact در صورت پیدا شدن، در غیر این صورت None.
        """
        for contact in self.contacts.values():
            if (identifier.lower() in contact.person.first_name.lower() or
                    identifier.lower() in contact.person.last_name.lower() or
                    identifier == contact.person.phone):
                return contact
        return None

    def display(self):
        for contact in self.contacts.values():
            print(contact)
            print("-" * 30)


# مثال استفاده از کلاس‌ها
if __name__ == "__main__":
    phonebook = PhoneBook()

    # ایجاد آدرس و شخص
    address1 = Address("Tehran", "Vali Asr", "123")
    person1 = Person(1, "Ali", "Rezaei", "09123456789", "ali@example.com")
    contact1 = Contact(person1, address1)

    # افزودن تماس
    phonebook.add_contact(contact1)

    # جستجوی مشتری (خروجی consistent: یا Contact یا None)
    result = phonebook.search_customer("Ali")
    if result is None:
        print("Unknown Customer")
    else:
        print(result)

    # جستجوی مشتری‌ای که وجود نداره
    result2 = phonebook.search_customer("Sara")
    if result2 is None:
        print("Unknown Customer")
    else:
        print(result2)

    # نمایش تمام تماس‌ها
    phonebook.display()
