"""
Project Title: Advanced Rule-Based Chatbot
Internship Task: Basic Chatbot (Task 4)
Description:
An advanced rule-based chatbot with time-based greetings,
current date & time display, user personalization,
and menu-driven interaction.
"""

import datetime

# ---------- Utility Functions ----------

def time_based_greeting():
    hour = datetime.datetime.now().hour
    if hour < 12:
        return "Good Morning ☀️"
    elif hour < 18:
        return "Good Afternoon 🌤️"
    else:
        return "Good Evening 🌙"

def current_time():
    now = datetime.datetime.now()
    return now.strftime("%I:%M %p")

def current_date():
    today = datetime.datetime.now()
    return today.strftime("%d %B %Y")

def show_menu():
    print("\nYou can try:")
    print("• hello")
    print("• how are you")
    print("• show time")
    print("• show date")
    print("• what can you do")
    print("• bye")

# ---------- Chatbot Logic ----------

def chatbot():
    print("======================================")
    print("      ADVANCED PYTHON CHATBOT 🤖      ")
    print("======================================")
    print(time_based_greeting())

    name = input("\nBot: What's your name?\nYou: ")
    print(f"Bot: Nice to meet you, {name}! 😊")

    show_menu()

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input in ["bye", "exit", "quit"]:
            print(f"Bot: Goodbye {name}! 👋")
            print("Bot: Have a great day!")
            break

        elif "hello" in user_input or "hi" in user_input:
            print(f"Bot: Hello {name}! 😊")

        elif "how are you" in user_input:
            print("Bot: I'm doing great! Thanks for asking.")

        elif "show time" in user_input or "time" in user_input:
            print("Bot: Current Time ⏰:", current_time())

        elif "show date" in user_input or "date" in user_input:
            print("Bot: Today's Date 📅:", current_date())

        elif "what can you do" in user_input:
            print("Bot: I can greet you based on time,")
            print("     show current date and time,")
            print("     and have basic conversations.")

        else:
            print("Bot: Sorry, I didn't understand that.")
            show_menu()

# ---------- Start Chatbot ----------
chatbot()