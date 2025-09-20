MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}

def get_report():
    print(f'Water: {resources["water"]}ml')
    print(f'Milk: {resources["milk"]}ml')
    print(f'Coffee: {resources["coffee"]}g')
    print(f'Money: {resources["money"]}$')

def insert_coins():
    print("Please insert coins.")
    quarter_quantity = int(input("How many quarters?: "))
    dime_quantity = int(input("How many dimes?: "))
    nickel_quantity = int(input("How many nickles?: "))
    penny_quantity = int(input("How many pennies?: "))
    user_credit = (quarter_quantity * 0.25) + (dime_quantity * 0.1) + (nickel_quantity * 0.05) + (penny_quantity * 0.01)
    return user_credit

def has_enough_credit(user_preference, user_credit):
    change = 0
    if user_credit < MENU[user_preference]["cost"]:
        enough_credit = False
    elif user_credit == MENU[user_preference]["cost"]:
        enough_credit = True
    else:
        change = user_credit - MENU[user_preference]["cost"]
        enough_credit = True
    return enough_credit, change

def check_ingredients(user_preference):
    have_enough_ingredients = True
    if user_preference == "espresso":
        if resources["water"] >= MENU["espresso"]["ingredients"]["water"]:
            if resources["coffee"] >= MENU["espresso"]["ingredients"]["coffee"]:
                return have_enough_ingredients
            else:
                print("The machine doesn't have enough coffee.")
                have_enough_ingredients = False
        else:
            print("The machine doesn't have enough water.")
            have_enough_ingredients = False
    elif user_preference == "latte":
        if resources["water"] >= MENU["latte"]["ingredients"]["water"]:
            if resources["coffee"] >= MENU["latte"]["ingredients"]["coffee"]:
                if resources["milk"] >= MENU["latte"]["ingredients"]["milk"]:
                    return have_enough_ingredients
                else:
                    print("The machine doesn't have enough milk.")
                    have_enough_ingredients = False
            else:
                print("The machine doesn't have enough coffee.")
                have_enough_ingredients = False
        else:
            print("The machine doesn't have enough water.")
            have_enough_ingredients = False
    elif user_preference == "cappuccino":
        if resources["water"] >= MENU["cappuccino"]["ingredients"]["water"]:
            if resources["coffee"] >= MENU["cappuccino"]["ingredients"]["coffee"]:
                if resources["milk"] >= MENU["cappuccino"]["ingredients"]["milk"]:
                    return have_enough_ingredients
                else:
                    print("The machine doesn't have enough milk.")
                    have_enough_ingredients = False
            else:
                print("The machine doesn't have enough coffee.")
                have_enough_ingredients = False
        else:
            print("The machine doesn't have enough water.")
            have_enough_ingredients = False
    return have_enough_ingredients

def make_coffee(user_preference):

    if user_preference == "espresso" and check_ingredients(user_preference) == True:
        resources["water"] -= MENU["espresso"]["ingredients"]["water"]
        resources["coffee"] -= MENU["espresso"]["ingredients"]["coffee"]
        resources["money"] += MENU["espresso"]["cost"]
    elif user_preference == "latte" and check_ingredients("latte") == True:
        resources["water"] -= MENU["latte"]["ingredients"]["water"]
        resources["coffee"] -= MENU["latte"]["ingredients"]["coffee"]
        resources["milk"] -= MENU["latte"]["ingredients"]["milk"]
        resources["money"] += MENU["latte"]["cost"]
    elif user_preference == "cappuccino" and check_ingredients(user_preference) == True:
        resources["water"] -= MENU["cappuccino"]["ingredients"]["water"]
        resources["coffee"] -= MENU["cappuccino"]["ingredients"]["coffee"]
        resources["milk"] -= MENU["cappuccino"]["ingredients"]["milk"]
        resources["money"] += MENU["cappuccino"]["cost"]
    print(f"Here's your {user_preference}! Bon appetit!")


def ask_for_coffee():
    user_preference_coffee = input("What would you like? (espresso/latte/cappuccino): ")
    if user_preference_coffee == "report":
        get_report()
        return
    while user_preference_coffee not in MENU:
        user_preference_coffee = input("You've answered incorrectly. Please input espresso, latte or cappuccino.")
        if user_preference_coffee == "report":
            get_report()
            return
    if check_ingredients(user_preference_coffee):
        user_credit = insert_coins()
        enough_credit, change = has_enough_credit(user_preference_coffee, user_credit)
        if enough_credit:
            make_coffee(user_preference_coffee)
            if change > 0:
                print(f"Here is your change: ${change:.2f}")
        else:
            print("Not enough credit. Money refunded.")

user_done = False
while not user_done:
    ask_for_coffee()
    user_done = True if input("Would you like to order? (y/n) :  ") == "n" else False
    print("Goodbye!")