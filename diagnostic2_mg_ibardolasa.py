plain_cheese = 10.00
toppings = {
    "pepperoni": 1.50,
    "mushroom": 1.50,
    "extra_cheese": 1.50
}


def calculate_total(toppings_count):
    while toppings_count < 0:
        print("please enter your topping")
        selected_topping = input("enter what toppings you want: ")
        if selected_topping not in toppings:
            print("Not in menu")
            continue
        
        toppings_count = int(input("Enter the number of toppings: "))
        

    total = plain_cheese + (toppings["pepperoni"] * toppings_count) + (toppings["mushroom"] * toppings_count) + (toppings["extra_cheese"] * toppings_count)
    return total
