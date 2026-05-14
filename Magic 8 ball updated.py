import random
import time  # For dramatic pauses

# 🎩 Welcome the user with flair
print("🔮 Welcome to the Magic 8-Ball of Eternal Wisdom 🔮\n")

# Get user input and clean it
name = input("✨ What is your name, oh curious soul? ").strip()
question = input("🤔 Speak now: What is your Yes/No question? ").strip()

# Simulate the ball thinking
print("\n🎱 Shaking the Magic 8-Ball...")
time.sleep(1.2)
print("🔍 Gazing into the void...")
time.sleep(1.2)

# Generate a random number
random_number = random.randint(1, 20)

# Expanded and entertaining answer bank
answers = {
    1: "Yes - definitely. 🌟",
    2: "It is decidedly so. 🧘",
    3: "Without a doubt. 💯",
    4: "You may rely on it. 😌",
    5: "As I see it, yes. 👀",
    6: "Most likely. 🧐",
    7: "Outlook good. 👍",
    8: "Yes, and take the leap! 🪂",
    9: "Signs point to yes. 🔭",
    10: "Absolutely, but wear lucky socks. 🧦",
    11: "Reply hazy, try again. 🌫️",
    12: "Ask again later... I’m on a break. ☕",
    13: "Better not tell you now. 😶",
    14: "Concentrate and ask again. 🌀",
    15: "My sources say no. 🧠",
    16: "Outlook not so good. 😬",
    17: "Very doubtful. 🚫",
    18: "LOL. As if. 😂",
    19: "Nope. Not today, Satan. 👿",
    20: "Only if you bring snacks. 🍕"
}

# Get response or fallback
answer = answers.get(random_number, "Oops... the spirits are unavailable. 🪦")

# Handle input errors or display result
if not name and not question:
    print("\n⚠️ Please provide both your name and a question so the spirits may hear you.")
elif not name:
    print(f"\n🗣️ A mysterious stranger asks: {question}")
    print(f"🎱 Magic 8-Ball whispers: {answer}")
elif not question:
    print(f"\n{name}, you must ask a question. The 8-Ball cannot read minds... yet. 🧠")
else:
    print(f"\n{name} asks: {question}")
    print(f"🎱 Magic 8-Ball answers: {answer}")
