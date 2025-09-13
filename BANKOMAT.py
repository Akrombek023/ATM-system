 # 1. PAROL ISHLASH KERAK
 # 2. PUL YECHISH
 # 3. PUL QOSHISH
 # 4. BALANSDI KORISH
 # 5. SMS HIZMATNI YOQISH
 # 6. SMS HIZMATNI OCHIRISH

# BISMILLAH

import json
import os

FILE_NAME = "atm.json"

def load_users():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'w')as f:
            json.dump([], f)
    with open(FILE_NAME)as f:
        return json.load(f)

def save_users(atm):
    with open(FILE_NAME, 'w')as f:
        json.dump(atm, f, indent=4)

#login
def login():
    cardnumber = input("karta raqam kiriting")
    password = input("Parol kiriting")

    with open("atm.json", 'r')as f:
        atm = json.load(f)

    for user in atm:
        if user['cardnumber'] == cardnumber and user['password'] == password:
            print(f"Xush kelibsiz Akrom sizning karta raqamingiz, {cardnumber}!")
            return user

    print("Login yoki parol noto'g'ro.")
    return None #topilmasa None qaytadi

#balance
def show_balance(atm):
    print(f"Balansizgiz: {atm['balance']} so'm")


#deposit
from datetime import datetime #sana va vaqt uchun kerak

def deposit(atm):
    try:
        amount = int(input("Qo'shmoqchi bo'lgan summani kiriting:"))
        if amount <= 0:
            print("Noto'g'ri summa.")
            return

        atm['balance']+=amount

        #Tranzaksiya tarixiga yozamiz
        atm['transactions'].append({
            "type": "deposit",
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        print(f"{amount} so'm muvofiqiyatli qo'shildi.")
        print(f"Yangi balans: {atm['balance']} so'm" )

    except ValueError:
        print("Faqat butun son kiriting.")


def withdraw(atm):
    try:
        amount = int(input("Yechmoqchi bo'lgan summani kiriting"))
        if amount <= 0:
            print("Noto'g'ri summa.")
            return
        if atm['balance'] >= amount:
            atm['balance'] -= amount

            atm['transactions'].append({
                "type": "withdraw",
                "amount": amount,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M")
            })

            print(f"{amount} so'm yechildi.")
            print(f"Yangi balans: {atm['balance']} so'm")
        else:
            print("Balansda yetarli mablag' yo'q.")
    except ValueError:
        print("Faqat butun son kiriting")





def phone(user):
    tanlov = input("SMS xabarnoma yoqilsinmi? (ha/yo'q): ").lower()
    if tanlov == 'ha':
        tel = input("Telefon raqamingizni kiriting (masalan: +998942442923): ")
        user['telefon'] = tel
        print("SMS xabarnoma yoqildi.")
    else:
        print("SMS xabarnoma yoqilmadi.")



def update_user():
    atm = load_users()
    for u in atm:
        if u['cardnumber'] == ['cardnumber']:
            u.update(atm)
            break
    save_users(atm)

def menu(atm):
    while True:
        print("\n BANK MENU")
        print("1. Balansni ko‘rish")
        print("2. Pul qo‘shish")
        print("3. Pul yechish")
        print("4. Sms uchun telefon raqam kirgazing")
        print("5. Chiqish")

        tanlov = input("Tanlovni kiriting (1-5): ")

        if tanlov == '1':
            show_balance(atm)

        elif tanlov == '2':
            deposit(atm)
            update_user()

        elif tanlov == '3':
            withdraw(atm)
            update_user()

        elif tanlov == '4':
            phone(atm)
            update_user()


        elif tanlov == '5':
            print("Tizimdan chiqildi.")
            break

        else:
            print("Noto‘g‘ri tanlov! 1 dan 5 gacha raqam kiriting.")


atm = login()
if atm:
    menu(atm)



