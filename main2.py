import re, random
from colorama import Fore, init

init(autoreset=True)

destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"],
    "deserts": ["Sahara Desert", "Dubai Desert", "Thar Desert"],
    "forests": ["Amazon Rainforest", "Black Forest", "Congo Rainforest"],
    "islands": ["Santorini", "Hawaii", "Fiji"],
    "historical": ["Rome", "Athens", "Cairo"],
    "adventure": ["Queenstown", "Banff", "Patagonia"]
}

def normalize_input(text):
    return re.sub(r"\s+", "", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: What type of destination do you prefer?")
    print(Fore.MAGENTA + "(beaches, mountains, cities, deserts, forests, islands, historical, adventure)")
    
    preference = input(Fore.YELLOW + "You: ")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You: ").lower()

        if answer == "yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}! 🌍✨")
        elif answer == "no":
            print(Fore.RED + "TravelBot: No worries! Let me pick another one.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: Hmm? I didn’t get that. Restarting...")
            recommend()
    else:
        print(Fore.RED + "TravelBot: I can only suggest from the categories listed above.")

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot ✈️")
    name = input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")

    while True:
        user_input = input(Fore.YELLOW + f"{name}: ")
        user_input = normalize_input(user_input)

        if "recommend" in user_input or "suggest" in user_input:
            recommend()
        elif "help" in user_input:
            print(Fore.CYAN + "TravelBot: You can say things like 'recommend', 'suggest', or 'bye'.")
        elif "options" in user_input:
            print(Fore.MAGENTA + "TravelBot: Available categories → beaches, mountains, cities, deserts, forests, islands, historical, adventure.")
        elif "exit" in user_input or "bye" in user_input:
            print(Fore.CYAN + "TravelBot: Safe travels! Goodbye! 🌏")
            break
        else:
            print(Fore.RED + "TravelBot: I'm not sure I understood. Try 'recommend', 'options', or 'help'.")
        
if __name__ == "__main__":
    chat()
