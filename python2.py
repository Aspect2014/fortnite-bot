import re,random
from colorama import Fore,init

init(autoreset=True)

fortnitedropspots={
    "Ranked Drop Spots":["clawsy lodge","tiptop terrace","sus studios","humble hills"],
    "normal dropspots":["lethal labs","battle boulevard","classified canyon","sandy strips"],
    "tournament dropspots":["sus studios","latte landing","ripped tides","bumpy bay"],
}



def normalize_input(text):
    return re.sub(r"\s+"," ",text.lower())

def recommend():
    print(Fore.CYAN+"fortnitelootfinderbot: Ranked Drop Spots,normal dropspots or tournament dropspots?")
    preferance= input(Fore.YELLOW+"you:")
    preferance= normalize_input(preferance)

    if preferance in fortnitedropspots:
        suggestion = random.choice(fortnitedropspots[preferance])
        print(Fore.GREEN+f"fortnitelootfinderbot:How about {suggestion}")
        print(Fore.CYAN+"fortnitelootfinderbot:do you like it yes or no?")
        answer=input(Fore.YELLOW+"you:").lower()

        if answer=="yes":
            print(Fore.GREEN+"fortnitelootfinderbot:awesome enjoy get all that loot and go win the game!!!")
        elif answer=="no":
            print(Fore.RED+"fortnitelootfinderbot:Lets try another!!!")
            recommend()
        else:
            print(Fore.RED+"fortnitelootfinderbot: bruh can you just like one like its not that hard but whatever i will try again!!!")
            recommend()
    else:
            print(Fore.RED+"fortnitelootfinderbot:Sorry i dont have that fortnite drop spot!!!")
            recommend()


def chat():
     print(Fore.CYAN+"hello i am fortnitelootfinderbot")
     name=input(Fore.YELLOW+"your name?")
     print(Fore.GREEN+f"not noce to meet you {name}")
     print(Fore.MAGENTA+"\n i can ")
     print(Fore.GREEN+"\n suggest fortnite dropspots based on the chapter 7 map.(say recommend) ")
     
     while True:
          user_input=input(Fore.YELLOW+f"{name}:")
          user_input=normalize_input(user_input)
          if "recommend" in user_input:
               recommend()
         
          else:
               print(Fore.RED+"travelbot:i didnt get you.")
chat()