import re,random
from datetime import datetime,date

bot_name="Bot_Rule"

def normalize(text):
    text=text.lower()
    text=re.sub(r"[^a-z0-9\s]","",text) #to remove punctuation
    return text.strip()

def contains_any(text,keywords):
    return any(k in text for k in keywords)

def respond(user_input):
    text=normalize(user_input)

    if contains_any(text,["bye","exit","quit","goodbye"]):
        return "Goodbye!",True
    
    if contains_any(text,["hi","hello","hey","good morning"]):
        return random.choice([
            "Hello!  How can I help today?",
            "Hey there! Need anything?",
            "Hi! Type 'help' to see what I can do."
        ]), False
    
    if "help" in text:
        return ("I can greet you, tell time/date, tell a joke, "
                "respond to thanks, and exit when you say 'bye'. Try:\n"
                "- what time is it?\n- what's the date today?\n- tell me a joke\n- bye"), False
    
    if "time" in text:
        return datetime.now().strftime("It's %I:%M %p on %A."),False
    
    if "date" in text or "day" in text:
        return date.today().strftime("Today is %B %d, %Y (%A)."), False
    
    if "joke" in text or "funny" in text:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "I told my computer I needed a break—it went to sleep.",
            "There are 10 types of people: those who understand binary and those who don't."
        ]
        return random.choice(jokes), False
    
    if "thanks" in text or "thank you" in text:
        return "You're welcome !",False
    
    return "I'm not sure I understand. Type 'help' to see what I can do.", False

def chat():
    print(f"{bot_name}: Hi! Type 'help' to see what i can do.Type 'bye' to exit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{bot_name}: Bye!")
            break

        reply, end = respond(user_input)
        print(f"{bot_name}: {reply}")
        if end:
            break

if __name__ == "__main__":
    chat()

    


        
