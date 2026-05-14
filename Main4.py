import re, random
from colorama import Fore, init
init(autoreset=True)
destinations = {
    "beaches": ["Bali", "Maldives", "Hawaii", "Phuket", "Seychelles"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas", "Andes", "Pyrenees"],
    "cities": ["New York", "Paris", "Tokyo", "London", "Dubai"],
}
jokes=[
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "Why don't skeletons fight each other? They don't have the guts!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "Why did the tomato turn red? Because it saw the salad dressing!"
    ]
def normalize_text(text):
    return re.sub(r"s/+", " ", text.strip().lower())
def recommend():
    print(Fore.CYAN + "Travelbot: beaches, mountains, cities")
    preference = input(Fore.GREEN + "You: ")
    preference = normalize_text(preference)
    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.CYAN + f"Travelbot: I recommend visiting {suggestion}!")
        print(Fore.GREEN + "Do you like it? (yes/no)")
        ans= input(Fore.GREEN + "You: ").lower()
        if ans == "yes":
            print(Fore.CYAN + "Travelbot: Great! I hope you have an amazing trip!")
        elif ans == "no":
            print(Fore.RED + "Travelbot: No worries! Let's try again.")
            recommend()
        else:
            print(Fore.RED + "Travelbot: Let's try again.")
            recommend() 
    else:
        print(Fore.RED + "Sorry, I don't have that destination.")
        recommend()

def packing_tips():
    print(Fore.GREEN + "TravelBot: Where to?")
    des = normalize_text(input((Fore.GREEN + "You: ")))
    print(Fore.CYAN + "TravelBot: For how many days are you traveling?")
    days = int(input(Fore.GREEN + "You: "))
    print(Fore.CYAN + f"TravelBot: For a {days}-day trip to {des}, I recommend packing:")
    print(Fore.YELLOW + "-Pack Versatile clothing items that can be mixed and matched")
    print(Fore.YELLOW + "- Check the weather forecast for your destination and pack accordingly")
    print(Fore.YELLOW + "- Pack Charger for electronic devices")

def tell_joke():
    print(Fore.CYAN + f"TravelBot: Here's a joke for you: {random.choice(jokes)}")

def show_help():
    print(Fore.CYAN + "TravelBot: I can help you with the following commands:")
    print(Fore.YELLOW + "- recommend: Get travel destination recommendations based on your preferences")
    print(Fore.YELLOW + "- packing_tips: Get packing tips for your trip")
    print(Fore.YELLOW + "- tell_joke: Hear a travel-related joke")
    print(Fore.YELLOW + "- show_help: Show this help message")
    print(Fore.RED + "- exit: Exit the chat")

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot. What is your name?")
    user_name = input(Fore.GREEN + "You: ")
    print(Fore.GREEN + f"TravelBot: Nice to meet you, {user_name}! How can I assist you today?")

    show_help()

    while True:
        command = input(Fore.GREEN + "You: ").lower()
        if command == "recommend" or command == "suggest":
            recommend()
        elif command == "packing_tips" or command == "packing tips" or command == "packing" or command == "pack":
            packing_tips()
        elif command == "tell_joke" or command == "joke":
            tell_joke()
        elif command == "show_help" or command == "help" or command == "commands":
            show_help()
        elif command == "exit" or command == "quit":
            print(Fore.CYAN + "TravelBot: Goodbye! Safe travels!")
            break
        else:
            print(Fore.RED + "TravelBot: Sorry, I didn't understand that command. Please try again.")
if __name__ == "__main__":
    chat()