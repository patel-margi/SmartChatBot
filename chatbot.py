import datetime
import random

print("=" * 45)
print("      🤖 WELCOME TO SMART CHATBOT 🤖")
print("=" * 45)

name = input("Enter your name: ")
print(f"\nHello {name}! Nice to meet you.")
print("Type 'bye' to exit.\n")

jokes = [
    "Why do programmers prefer Python? Because it's easy to read!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Debugging: Being the detective in a crime movie where you are also the criminal!"
]

while True:
    user = input(f"{name}: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! How are you?")

    elif user == "how are you":
        print("Bot: I'm doing great. Thanks for asking!")

    elif user == "your name":
        print("Bot: My name is Smart ChatBot.")

    elif user == "my name":
        print(f"Bot: Your name is {name}.")

    elif user == "time":
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        print("Bot: Current Time:", current_time)

    elif user == "date":
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's Date:", current_date)

    elif user == "joke":
        print("Bot:", random.choice(jokes))

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print(f"Bot: Goodbye {name}! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand. Please try another question.")