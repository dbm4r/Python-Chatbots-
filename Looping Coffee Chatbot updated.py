import random

# --- BRANDING ---
CAFE_NAME = "☕ Brew & Byte Café"
BARISTA_NAME = "JavaBot"

# --- UTILITY FUNCTIONS ---

def print_message():
    print("Oops, that's not on the menu. Try picking one of the listed options.")

def get_input_with_exit(prompt):
    try:
        user_response = input(prompt + "\n> ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\n👋 Barista's out — come back soon!")
        exit()
    if user_response in ['stop', 'exit', 'quit', 'bye']:
        print("👋 Thanks for stopping by Brew & Byte. See you next time!")
        exit()
    return user_response

def get_valid_input(prompt, valid_options_dict):
    while True:
        user_response = get_input_with_exit(prompt)
        if user_response in valid_options_dict:
            return valid_options_dict[user_response]
        else:
            print_message()

def get_yes_no(prompt):
    while True:
        user_response = get_input_with_exit(prompt)
        if user_response in ['y', 'yes', 'sure']:
            return True
        elif user_response in ['n', 'no', 'nah']:
            return False
        else:
            print("Please respond with yes or no, my friend ☕.")

# --- DRINK ORDERING FUNCTIONS ---

def get_size_with_exit():
    size_options = {
        'a': 'small',
        'b': 'medium',
        'c': 'large'
    }
    return get_valid_input("What size can I get you? \n[a] Small ☕ \n[b] Medium ☕☕ \n[c] Large ☕☕☕", size_options)

def order_latte():
    milk_options = {
        'a': 'latte',
        'b': 'non-fat latte',
        'c': 'soy latte'
    }
    milk_type = get_valid_input("Choose your milk: \n[a] 2% milk 🥛 \n[b] Non-fat milk 💧 \n[c] Soy milk 🌱", milk_options)

    temp_options = {
        'a': '',
        'b': 'iced '
    }
    temp_prefix = get_valid_input("Hot or iced? \n[a] Hot 🔥 \n[b] Iced ❄️", temp_options)

    return temp_prefix + milk_type

def order_mocha():
    promo_options = {
        'a': 'peppermint mocha',
        'b': 'mocha'
    }
    drink = get_valid_input(
        "Our limited-edition *peppermint mocha* is 🔥 — wanna try it?\n[a] Count me in! 🍃\n[b] Maybe next time 😌",
        promo_options
    )

    if drink == 'peppermint mocha':
        print("Yum. Minty magic coming right up 💚.")
    else:
        print("No worries — classic mocha it is 🟤.")
    return drink

def get_drink_type_with_exit():
    drink_options = {
        'a': 'brewed coffee',
        'b': order_mocha,
        'c': order_latte,
        'd': lambda: 'cappuccino',
        'e': lambda: 'espresso',
        'f': lambda: 'flat white',
        'g': lambda: 'matcha latte',
        'h': lambda: 'cold brew'
    }
    while True:
        user_response = get_input_with_exit(
            "Pick your brew: \n"
            "[a] Brewed Coffee ☕ \n[b] Mocha 🍫 \n[c] Latte 🥛 \n[d] Cappuccino 🎩 \n"
            "[e] Espresso ⚡ \n[f] Flat White 🧾 \n[g] Matcha Latte 🍵 \n[h] Cold Brew 🧊"
        )
        if user_response in drink_options:
            try:
                drink_func = drink_options[user_response]
                return drink_func() if callable(drink_func) else drink_func
            except Exception as e:
                print(f"Uh-oh, something went wrong: {e}")
        else:
            print_message()

# --- MAIN CHATBOT LOOP ---

def coffee_bot():
    print(f"\n👋 Welcome to {CAFE_NAME} — where code meets caffeine.")
    print(f"I'm {BARISTA_NAME}, your digital barista today.")

    all_drinks = []
    order_count = 0

    while True:
        try:
            size = get_size_with_exit()
            drink_type = get_drink_type_with_exit()
            full_drink = f"{size} {drink_type}"

            print(f"✨ Great choice: {full_drink.upper()} is being brewed as we speak.")

            customer_name = get_input_with_exit("And who do I have the pleasure of serving?")
            print(f"Thanks, {customer_name.capitalize()}! 🧾 We’ll have your {full_drink} ready in no time.")

            all_drinks.append(full_drink)
            order_count += 1

            if not get_yes_no("Would you like another drink? \n[y / yes / sure] \n[n / no / nah]"):
                break
            else:
                witty = random.choice([
                    "Another round? I like your style 🔁.",
                    "One coffee is never enough, huh?",
                    "Caffeine loyalty is strong with this one 💪."
                ])
                print(witty)
        except Exception as err:
            print(f"Unexpected error: {err}")
            print("Let’s start that order over, no worries.")

    # Order summary
    print("\n📋 Order Summary:")
    for i, drink in enumerate(all_drinks, 1):
        print(f"{i}. {drink}")

    if order_count >= 3:
        print("💎 Loyal sipper alert! Thanks for the big order — next one’s on the house (virtually).")

    print(f"\nThanks for choosing {CAFE_NAME}. Come back for more sips & scripts! 👋")

# --- RUN ---
try:
    coffee_bot()
except Exception as e:
    print(f"\n⚠️ Fatal error: {e}")
    print("The café is closing early today. Sorry for the inconvenience!")
