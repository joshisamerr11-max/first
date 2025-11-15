MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 90,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 110,
    },
    "cappuccino": {
        "ingredients": {
            "water": 50,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 120,
    }
}
base_amount = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def enough_resources(order):
    for item in order:
        if order[item] >= resources[item]:
            print(f"there is not enough {item}:")
            return False
    return True
def insert_coins():
    print("Please insert coins")
    total = int(input("How many rupees?"))
    return total
def transaction_success(money_received, drink_cost):
    if money_received > drink_cost:
        balance = round(money_received-drink_cost , 2)
        print(f"Here is your balance {balance}rs:")
        global base_amount
        base_amount += drink_cost
        return True
    else:
        print("Not enough money : Money refunded")
        return False

def make_coffee(drink_name , order):
    for item in order:
        resources[item] -= order[item]
    print(f"here is your {drink_name}:☕")

machine_on = True
while machine_on:
    choice = input("What would you like? (latte/ espresso / cappuccino)")
    if choice == "off":
        machine_on = False
    elif choice =="report":
        print(f"water{resources['water']}: ml,")
        print(f"milk{resources['milk']}: ml,")
        print(f"coffe{resources['coffee']}: g")
        print(f"money : ${base_amount}")
    else:
        drink = MENU[choice]
        if enough_resources(drink["ingredients"]):
            paid = insert_coins()
            if transaction_success(paid, drink["cost"]):
                make_coffee(choice , drink["ingredients"])




