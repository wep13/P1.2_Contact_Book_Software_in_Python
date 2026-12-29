#Importiamo re per gestire espressioni regex
import re
#Importiamo json per il salvataggio sul file
import json

#Regex che trova tutto ciò che non è lettera, spazio, trattino o apostrofo
invalid_expression = r"[^\w '-]|[\d_]"

#Regex che trova tutto ciò che non è una cifra o il simbolo +
invalid_number = r"[^\d+]"

class Rubrica:

    def __init__(self):
        self.contacts = []

    def visualize_contacts(self):
        #Metodo che restituisce tutta la lista dei contatti
        return self.contacts

    def add_contact(self, name, surname, phone, email=None):
        contact = Contact(name, surname, phone, email)
        if self.find_contact(contact.name, contact.surname) is not None:
            raise ValueError(f'The contact {contact.name}, {contact.surname} is already in the rubrica')
        else:
            self.contacts.append(contact)

    def find_contact(self, name, surname):
        #Per ogni oggetto di tipo Contact che si trova nella lista...
        for contact in self.contacts:
            if contact.name == name and contact.surname == surname:
                return contact
        #Se il contatto non viene trovato si esce dal for e il metodo restituisce None
        return None

    def modify_contact(self, name, surname, name_new, surname_new, phone_new, email_new):
        contact = self.find_contact(name, surname)
        if contact is None:
            return 'Contact not found'

        #Se un campo è vuoto resta il valore attuale
        final_name = name_new.title() or contact.name
        final_surname = surname_new.title() or contact.surname

        #Il nuovo nome non deve appartenere già ad un altro contatto
        other = self.find_contact(final_name, final_surname)
        if other is not None and other is not contact:
            raise ValueError(f'The contact {final_name}, {final_surname} is already in the rubrica')

        contact.modify_contact(name_new, surname_new, phone_new, email_new)
        return f'Contact {name}, {surname} modified'

    def delete_contact(self, name, surname):
        contact = self.find_contact(name, surname)
        if contact is None:
            return 'Contact not found'

        self.contacts.remove(contact)
        return f'Contact {name}, {surname} deleted'

    #Metodo per salvare tutti i contatti nel JSON
    def save(self):
        json_list = []
        for contact in self.contacts:
            json_list.append(contact.to_dict())
        with open("rubrica.json", mode="w", encoding="utf-8") as file:
            json.dump(json_list, file, indent=4, ensure_ascii=False)

    #Metodo per caricare i contatti presenti nel file JSON
    def load(self):
        with open("rubrica.json", encoding="utf-8") as file:
            for contact in json.load(file):
                self.add_contact(contact['name'], contact['surname'], contact['phone'], contact['email'])



class Contact:
    def __init__(self, name, surname, phone, email=None):

        self.name = self.check_name(name).title()
        self.surname = self.check_surname(surname).title()
        self.phone = self.check_phone(phone)
        self.email = self.check_email(email)

    #Definiamo come python deve mostrare gli oggetti della classe Contact quando vengono stampati
    def __str__(self):
        return f"Name: {self.name}, Surname: {self.surname}, Phone: {self.phone}, e-mail: {self.email}"

    def check_name(self, name):
        #Se il nome contiene numeri o caratteri speciali facciamo il raise di una eccezione
        if name == "":
            raise ValueError('the name cannot be empty')
        if re.search(invalid_expression, name):
            raise ValueError('the name contains numbers or special characters')
        #Se non si alza eccezione il nome è valido e viene restituito
        return name

    def check_surname(self, surname):
        if surname == "":
            raise ValueError('the surname cannot be empty')
        if re.search(invalid_expression, surname):
            raise ValueError('the surname contains numbers or special character')
        return surname

    def check_phone(self, phone):
        if phone == "":
            raise ValueError('the phone number cannot be empty')
        if re.search(invalid_number, phone):
            raise ValueError('the phone numbers contains letters or special characters')
        return phone

    def check_email(self, email):
        if email is None:
            pass
        elif "@" not in email:
            raise ValueError('the email must contain @')
        elif "." not in email.split('@')[1]:
            raise ValueError('the email domain must contain a dot')
        return email

    def modify_contact(self, name_new, surname_new, phone_new, email_new):

        #Prima di sovrascrivere i valori eseguo i controlli che tutti i dati siano validi
        if name_new !="":
            self.check_name(name_new)
        if surname_new != "":
            self.check_surname(surname_new)
        if phone_new != "":
            self.check_phone(phone_new)
        if email_new != "":
            self.check_email(email_new)

        #Se tutto è valido allora sovrascrivo, così un'eccezione non può lasciare il contatto modificato a metà
        if name_new !="":
            self.name = name_new.title()
        if surname_new !="":
            self.surname = surname_new.title()
        if phone_new != "":
            self.phone = phone_new
        if email_new != "":
            self.email = email_new

    #Metodo che converte il contatto in un dizionario
    def to_dict(self):
        return {'name': self.name, 'surname': self.surname, 'phone': self.phone, 'email':self.email}


def show_help():
    """
    Return the list of the available commands.
    """
    return """The available commands are the following:
    visualize: shows all the contacts in the Rubrica
    search: searches by name and surname for a contact in the Rubrica
    add: adds a contact to the Rubrica
    modify: modifies an existing contact in the Rubrica
    delete: deletes an existing contact in the Rubrica
    help: shows all the available commands
    close: closes the program
    """

def visualize(rubrica):
    """
    Show the entire rubrica
    """
    if not rubrica.visualize_contacts():
        print('Rubrica is empty')
    else:
        for contact in rubrica.visualize_contacts():
            print(contact)

def add(rubrica):
    """
    Add a contact to the rubrica.
    """
    print('Input the name of the contact to add')
    contact_name = input().title().strip()

    print('Input the surname of the contact to add')
    contact_surname = input().title().strip()

    print('Input the phone of the contact to add')
    contact_phone = input().strip()

    print('Input the email of the contact to add (press enter if unknown)')
    contact_email = input().strip()
    if contact_email == "":
        contact_email = None

    try:
        rubrica.add_contact(contact_name, contact_surname, contact_phone, contact_email)
        return f'Added to the rubrica the contact {contact_name}, {contact_surname}'
    except ValueError as e:
        return f'Contact not created because: {e}'

def search(rubrica):
    """
    Search for an existing contact in the rubrica and return it if found
    """
    if not rubrica.visualize_contacts():
        return 'Rubrica is empty'
    else:
        print('Input the name of the contact to search')
        contact_name = input().title().strip()
        print('Input the surname of the contact to search')
        contact_surname = input().title().strip()

        contact = rubrica.find_contact(contact_name, contact_surname)

        if contact is None:
            return 'Contact not found'
        else :
            return contact


def modify(rubrica):
    """
    Modify an existing contact in the rubrica
    """
    print('Input the name of the contact to modify')
    contact_name = input().title().strip()
    print('Input the surname of the contact to modify')
    contact_surname = input().title().strip()

    contact = rubrica.find_contact(contact_name, contact_surname)
    if contact is None:
        return 'Contact not found'
    else :
        try:
            print('Input the new name to assign. Press enter to keep the current one')
            new_name = input().title().strip()
            print('Input the new surname to assign. Press enter to keep the current one')
            new_surname = input().title().strip()
            print('Input the new phone to assign. Press enter to keep the current one')
            new_phone = input().strip()
            print('Input the new email to assign. Press enter to keep the current one')
            new_email = input().strip()
            return rubrica.modify_contact(contact_name, contact_surname, new_name, new_surname, new_phone, new_email)
        except ValueError as e:
            return f'Contact not modified because: {e}'


def delete(rubrica):
    """
    Delete an existing contact from the rubrica
    """
    print('Input the name of the contact to delete')
    contact_name = input().title().strip()
    print('Input the surname of the contact to delete')
    contact_surname = input().title().strip()

    return rubrica.delete_contact(contact_name, contact_surname)





