def display_menu():
    print("Contact Book Menu:")
    print("1. Add Contact")
    print("2. View Contact")
    print("3. Edit Contact")
    print("4. Delete Contact")
    print("5. List All Contacts")
    print("6. Exit")
def add_contact(contact_book):
    name=input("enter your name:")
    phone=input("enter your number phone:")
    email=input("enter your email:")
    address=input("enter you address:")
    if name in contact_book:
        print("Contact already exists!")
    else:
        contact_book[name]={
            "phone": phone,
            "email": email,
            "address": address
        }
        print("Contact added successfully!")
def view_contact(contact_book):
    contact_name=input("enter the name of your contact:")
    if contact_name in contact_book:
        print("Name:",contact_name)
        print("Phone:",contact_book[contact_name]["phone"])
        print("Email:",contact_book[contact_name]["email"])
        print("Address:",contact_book[contact_name]["address"])
    else:
        print("Contact not found!")
def edit_contact(contact_book):
    contact_name=input("enter the name of your contact:")
    if contact_name in contact_book:
        contact_phone=input()
        contact_email=input()
        contact_address=input()
        contact_book[contact_name]["phone"]=contact_phone
        contact_book[contact_name]["email"]=contact_email
        contact_book[contact_name]["address"]=contact_address
        print("Contact updated successfully!")
    else:
        print("Contact not found!")
def delete_contact(contact_book):
    contact_name=input("entrer the name of your contact:")
    if contact_name in contact_book:
        contact_book.pop(contact_name)
        print("Contact deleted successfully!")
    else:
        print("Contact not found!")
def list_all_contacts(contact_book):
    r=0
    if len(contact_book) == r:
        print("No contacts available.")
    else:
        for k in contact_book:
            print("Name:",k)
            print("Phone:",contact_book[k]["phone"])
            print("Email:",contact_book[k]["email"])
            print("Address:",contact_book[k]["address"])
            print()
contact_book={}
while True:
    display_menu()
    a=input("make your choice:")
    if a == "1":
        add_contact(contact_book)
    elif a == "2":
        view_contact(contact_book)
    elif a =="3":
        edit_contact(contact_book)
    elif a =="4":
         delete_contact(contact_book)
    elif a =="5":
        list_all_contacts(contact_book)
    elif a=="6":
        break
    else:
        print("Invalid choice. Please try again.")