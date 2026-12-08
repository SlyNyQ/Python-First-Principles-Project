# TODO: 2. Check resources sufficient to make drink order
def resource_check(order, resources):
    for item in order["ingredients"]:
        if order["ingredients"][item] > resources[item]:
            return f"Not enough {item}"
    return "Okay"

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
}

coins = {
    "penny": 0.01,
    "nickel": 0.05,
    "dime": 0.10,
    "quarter": 0.25,
}
print(type(coins["penny"]))
# TODO: 1. Print  a report of all the coffee resources
def print_report(resources):
    for key in resources:
        print(f"{key}: {resources[key]}")

# TODO: 5. Process coins.
def take_coins(p,n,d,q, coins):
    p_total = p * coins["penny"]
    n_total = n * coins["nickel"]
    d_total = d* coins["dime"]
    q_total = q* coins["quarter"]
    total = p_total + n_total + d_total + q_total
    print(q_total, d_total, n_total, p_total)
    return total
print_report(resources)

# TODO: 7. Make Coffee.
def make_coffee(MENU, coffee_choice, resources):
    ingredients = MENU[coffee_choice]["ingredients"]

    for item in ingredients:
        resources[item] -= ingredients[item]

    print(f"Your {coffee_choice} is ready")
    return resources

turn_off = False
# TODO: 3. Prompt user by asking “ What would you like?
while turn_off == False:
    coffee_choice = str(input("What would you like? (espresso/latte/cappuccino/off):"))
    # TODO: 4. Turn off the Coffee Machine by entering “ off ” to the prompt.
    if coffee_choice == "off":
        print_report(resources)
        print("Thank you for your time!")
        turn_off = True
    elif coffee_choice == "report":
        print_report(resources)
    elif coffee_choice in MENU:
        cof = MENU[coffee_choice]
        #print_report(resources)
        check = resource_check(cof, resources)
        if check != "Okay":
            print(check)
        else:
            #resource_check(cof, resources)
            print(f"You chose {coffee_choice}")
            print("Please insert coins.")
            q = float(input("how many quarters?:"))
            d = float(input("how many dimes?:"))
            n = float(input("how many nickels?:"))
            p = float(input("how many pennies?:"))
            total = round(take_coins(p,n,d,q,coins),2)
            remainder = 0
            # TODO: 6. Check transaction successful?
            if total >= cof["cost"]:
                resources = make_coffee(MENU, coffee_choice, resources)
                cost = float(cof['cost'])
                remainder = round((total - cost),2)
                print(f"The total provided ${total}")
                print(f"The cost of the drink is ${round(cost,2)}")
                print(f"Your remaining money is ${remainder}")
            else:
                print("Sorry that's not enough money. Money refunded.")

    else:
        print("Invalid choice.")












