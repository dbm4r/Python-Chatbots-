# 🍕 Pizza Topping List
toppings = ["pepperoni", "pineapple", "cheese", "sausage", "olives", "anchovies", "mushrooms"]
prices = [2, 6, 1, 3, 2, 7, 2]

# 🔍 Count how many $2 pizzas there are
num_two_dollar_slices = prices.count(2)
print(f"\n📦 We have {num_two_dollar_slices} types of pizza priced at $2.00.")

# 📊 Total number of pizza types
num_pizzas = len(toppings)
print(f"📋 We sell {num_pizzas} different kinds of pizza!\n")

# 🧾 Build menu with price–topping pairs
pizza_and_prices = [
    [2, "pepperoni"],
    [6, "pineapple"],
    [1, "cheese"],
    [3, "sausage"],
    [2, "olives"],
    [7, "anchovies"],
    [2, "mushrooms"]
]

# ✅ Sort by price (ascending)
pizza_and_prices.sort()

# 💰 Display sorted menu
print("🍽️ Pizza Menu :")
for price, topping in pizza_and_prices:
    print(f" - {topping.title():<12} ${price:.2f}")

# 🏷️ Identify the cheapest and priciest pizzas
cheapest_pizza = pizza_and_prices[0]
priciest_pizza = pizza_and_prices[-1]

# ❌ Remove priciest from stock
pizza_and_prices.pop()

# 🆕 Add a new topping with mid-range price
pizza_and_prices.insert(4, [2.5, "peppers"])

# 🛒 Show updated menu
print("\n🛍️  Updated Menu:")
for price, topping in pizza_and_prices:
    print(f" - {topping.title():<12} ${price:.2f}")

# 🏆 Highlight the top 3 cheapest
three_cheapest = pizza_and_prices[:3]
print("\n🔥  3 Best Budget Picks:")
for price, topping in three_cheapest:
    print(f" - {topping.title()} (${price:.2f}) — Great Value!")

# 🧠 Bonus Idea: promote the cheapest one
print(f"\n⭐ Try our special: {cheapest_pizza[1].title()} pizza for only ${cheapest_pizza[0]:.2f}!")
