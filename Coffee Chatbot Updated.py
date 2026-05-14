# === Theme definitions ===
themes = {
    'cyberpunk': {
        'name': 'Cyberpunk Café',
        'greeting': "▌█▒▒▒▒▒ SYSTEM READY ▒▒▒▒▒█▐\n💀 Welcome to Cyberpunk Café — fueling your circuits since 2088.",
        'confirmation': lambda item, price: f"⚡ Order received: {item.upper()} — 💳 ${price:.2f} charged to your crypto-wallet.",
        'farewell': lambda name: f"\n🧾 Order encoded, {name}. Your synthbrew will deploy shortly. Stay jacked-in.\n",
        'error': "❌ GLITCH DETECTED: Invalid input. Try again, console cowboy.\n"
    }
}

# === Set active theme ===
active_theme = themes['cyberpunk']

# === Main bot function ===
def coffee_bot():
    print(active_theme['greeting'])  # Show the theme's custom greeting
    orders = []
    total_price = 0.0

    while True:
        size = get_size()  # Ask for drink size
        temperature = get_temperature()  # Ask if hot or iced
        drink_type, drink_price = get_drink_type()  # Ask for drink type
        full_drink = f"{temperature} {size} {drink_type}"  # Start building drink description

        # Ask for extra milk option if it's a Latte
        if drink_type == "Latte":
            milk = get_milk_type()
            full_drink += f" with {milk} milk"
        # Ask for whipped cream if Hot Chocolate
        elif drink_type == "Hot Chocolate":
            whipped = wants_whipped_cream()
            if not whipped:
                full_drink += " without whipped cream"

        # Ask about cup type
        cup = get_cup_choice()
        full_drink += f" in a {cup}"

        # Confirm the order and show price
        print(active_theme['confirmation'](full_drink, drink_price))
        orders.append(full_drink)
        total_price += drink_price

        # Ask if they want to order another
        another = input("\nWould you like to order another drink? (yes/no)\n> ").strip().lower()
        if another not in ['yes', 'y']:
            break

    # Ask for customer's name to complete the order
    customer_name = input("\nCan I get your name to finalize the order?\n> ")
    print(active_theme['farewell'](customer_name))  # Show themed goodbye message

    # Show order summary
    print("🧾 Your Order Summary:")
    for i, item in enumerate(orders, 1):
        print(f"  {i}. {item}")
    print(f"\n💵 Total: ${total_price:.2f}")

# === Utility function to print error message ===
def print_message():
    print(active_theme['error'])

# === Drink size selection ===
def get_size():
    size_choice = input("\nChoose your drink size:\n[a] Small\n[b] Medium\n[c] Large\n> ").strip().lower()
    sizes = {'a': 'small', 'b': 'medium', 'c': 'large'}
    if size_choice in sizes:
        return sizes[size_choice]
    else:
        print_message()
        return get_size()

# === Temperature selection ===
def get_temperature():
    temp_choice = input("\nWould you like it hot or iced?\n[a] Hot\n[b] Iced\n> ").strip().lower()
    temps = {'a': 'hot', 'b': 'iced'}
    if temp_choice in temps:
        return temps[temp_choice]
    else:
        print_message()
        return get_temperature()

# === Drink type selection ===
def get_drink_type():
    print("\nWhat would you like to order?")
    print("[a] Brewed Coffee\n[b] Mocha\n[c] Latte\n[d] Espresso\n[e] Cappuccino\n[f] Hot Chocolate")
    choice = input("> ").strip().lower()
    drinks = {
        'a': ("Brewed Coffee", 2.50),
        'b': ("Mocha", 3.75),
        'c': ("Latte", 3.50),
        'd': ("Espresso", 2.00),
        'e': ("Cappuccino", 3.25),
        'f': ("Hot Chocolate", 3.00)
    }
    if choice in drinks:
        return drinks[choice]
    else:
        print_message()
        return get_drink_type()

# === Milk type selection for Latte ===
def get_milk_type():
    milk_choice = input("\nChoose your milk:\n[a] 2% Milk\n[b] Non-fat\n[c] Soy\n[d] Oat\n> ").strip().lower()
    milks = {'a': '2%', 'b': 'non-fat', 'c': 'soy', 'd': 'oat'}
    if milk_choice in milks:
        return milks[milk_choice]
    else:
        print_message()
        return get_milk_type()

# === Optional whipped cream for hot chocolate ===
def wants_whipped_cream():
    choice = input("\nDo you want whipped cream on that? (yes/no)\n> ").strip().lower()
    return choice in ['yes', 'y']

# === Cup type selection ===
def get_cup_choice():
    cup_choice = input("\nWill you use a plastic cup or bring your own?\n[a] Plastic Cup\n[b] Reusable Cup\n> ").strip().lower()
    cups = {'a': 'plastic cup', 'b': 'reusable cup'}
    if cup_choice in cups:
        return cups[cup_choice]
    else:
        print_message()
        return get_cup_choice()

# === Launch the chatbot ===
coffee_bot()
