import random
import time
from datetime import datetime
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from rich.markdown import Markdown
from rich.layout import Layout

console = Console()

# Tarot deck with meanings
tarot_deck = {
    1: ("The Magician", "You have the tools to manifest your goals."),
    2: ("The High Priestess", "Trust your intuition and inner wisdom."),
    3: ("The Empress", "Abundance and nurturing energy surround you."),
    4: ("The Emperor", "Structure, authority, and control are key."),
    5: ("The Hierophant", "Seek guidance in tradition or spiritual paths."),
    6: ("The Lovers", "Important relationships and choices are at play."),
    7: ("The Chariot", "Victory through determination and willpower."),
    8: ("Strength", "Inner courage and patience will serve you."),
    9: ("The Hermit", "Solitude brings insight and enlightenment."),
    10: ("Wheel of Fortune", "Fate is shifting; embrace the change."),
    11: ("Justice", "Fairness and truth are being revealed."),
    12: ("The Hanged Man", "Perspective is gained by letting go."),
    13: ("Death", "Transformation requires endings and release."),
    14: ("Temperance", "Balance and harmony must be restored."),
    15: ("The Devil", "What controls you must be confronted."),
    16: ("The Tower", "Sudden disruption leads to necessary change."),
    17: ("The Star", "Hope and inspiration are lighting the way."),
    18: ("The Moon", "Uncertainty requires faith in the unknown."),
    19: ("The Sun", "Joy, clarity, and success are yours."),
    20: ("Judgement", "Reflection leads to rebirth and renewal."),
    21: ("The World", "Wholeness, achievement, and fulfillment."),
    22: ("The Fool", "A new journey awaits. Embrace the unknown.")
}

def draw_tarot_card(deck):
    card_number = random.choice(list(deck.keys()))
    return deck.pop(card_number)

def animated_intro():
    console.clear()
    banner = Text("\n🔮 WELCOME TO THE COSMIC TAROT REVELATION 🔮\n", justify="center", style="bold magenta on black")
    console.print(banner)
    time.sleep(1.5)
    console.print(Markdown("> *Let the wisdom of the universe unveil your path...*"), justify="center")
    time.sleep(2)
    console.rule("[bold blue]Drawing the Cards...[/bold blue]")
    time.sleep(1.5)

def display_card(position, card_title, card_meaning):
    text = Text()
    text.append(f"{card_title}\n", style="bold magenta underline")
    text.append(f"\n{card_meaning}", style="italic cyan")
    panel = Panel(
        Align.center(text, vertical="middle"),
        title=f"[bold yellow]{position.upper()}[/bold yellow]",
        subtitle="✨ Cosmic Insight ✨",
        border_style="blue",
        width=60
    )
    console.print(panel)
    time.sleep(3)

def ending_sequence():
    console.rule("[bold green]Your Destiny Has Been Revealed[/bold green]")
    time.sleep(1)
    console.print(
        Markdown(
            f"**Reading Date:** `{datetime.now().strftime('%A, %B %d, %Y at %I:%M %p')}`\n\n"
            "> 🌌 *Let the stars guide you.*\n"
            "> 🌙 *Trust your intuition.*\n"
            "> ☀️ *Live your truth.*"
        ),
        justify="center"
    )
    console.print("\n[bold bright_white on magenta] Thank you for visiting the realm of Tarot. [/bold bright_white on magenta]\n")
    time.sleep(1.5)

def mindblowing_tarot_reading():
    animated_intro()

    spread = {
        "Past": draw_tarot_card(tarot_deck),
        "Present": draw_tarot_card(tarot_deck),
        "Future": draw_tarot_card(tarot_deck)
    }

    for position, (title, meaning) in spread.items():
        display_card(position, title, meaning)

    ending_sequence()

# Run it
mindblowing_tarot_reading()
