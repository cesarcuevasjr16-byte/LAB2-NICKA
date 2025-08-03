import time
import sys
import os

# Typing effect
def slow_print(text, delay=0.05):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

# Loading bar
def loading_bar(duration=2, steps=20):
    for i in range(steps):
        print("█", end='', flush=True)
        time.sleep(duration / steps)
    print()

# Clear screen
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Start
clear_screen()
slow_print("Hi Lab²! Before ta magsugod, unsa gani imo name?")
her_name = input("Ibutang diri imong name: ").strip().title()
clear_screen()

slow_print(f"Kumusta, {her_name}? Naa koy mga pangutana nga seryoso kaayo (char lang!)")
time.sleep(1)

questions = [
    f"{her_name}, mas love ko nimo kaysa sa pizza?",
    f"Moshare ka sa imong last nga chocolate para nako?",
    f"If mahimo ko'g baki, mu-kiss gihapon ka nako?",
    f"{her_name}, mu-hold ka gihapon sa akong kamot bisan gamay ug singot?",
    f"Makauwaw man pero, cute ba ko para nimo kung magbinugo ko?",
    f"{her_name}, mu-share gihapon ka sa imong fries bisan gutom na ka?",
    f"Kung maghaguros kog snore, love gihapon ko nimo?",
]

yes_count = 0

for i, q in enumerate(questions, 1):
    slow_print(f"\nPangutana {i}: {q}")
    answer = input("Tubag (yes/no): ").strip().lower()

    if answer == "yes":
        responses = [
            f"Sus, kabalo ko muingon jud kag yes, {her_name}.",
            f"Sweet ra kaayo ka, Love.",
            "Naa gyud kay dakong puwesto sa akong heart.",
            "Gi kilig ko gamay ani da!",
            "Lab², ikaw ra jud akong pangga.",
        ]
        slow_print(responses[i % len(responses)])
        yes_count += 1
    elif answer == "no":
        slow_print("Ahhh grabe hahaha")
        time.sleep(1)
        slow_print("Sige lang, kinsa raman gud ta HAHAHAHAHAHAHA")
    else:
        slow_print("Ambot nimo oy, dili man na yes or no. Hehe mysterious kaayo ka.")

time.sleep(1.5)
clear_screen()
slow_print("Gina-process pa ang resulta ha, ayaw'g kaba...")
loading_bar()

# Reveal the final message
clear_screen()
slow_print("\nTADAAA! Naa na ang resulta!", 0.07)
time.sleep(1)

if yes_count == len(questions):
    slow_print(f"\n{her_name}, ikaw na jud ang pinaka-best nga Lab² sa kalibutan.")
    slow_print("Congrats! Nakadaug kag unlimited hugs and kisses from Cesar.")
else:
    slow_print(f"\nNakakuha kag '{yes}' {yes_count} out of {len(questions)} ka pangutana.")
    slow_print(f"Pero bisan unsa pa na, Lab², love gihapon tika. Walay makapuli nimo.")

time.sleep(1.5)
slow_print("\nPero naa pa koy last nga butang para ipabasa nimo.")
time.sleep(2)
clear_screen()

# Final message
final_message = f"""
Dear {her_name} (akong Lab²),

Di ni siya super advanced nga program,
pero gi himo ni nako para lang nimo, gikan sa akong kasing-kasing.

Bisan unsa pa imo tubag sa mga pangutana, kabalo ko nga
ikaw ra akong pili-on pirme.

Salamat sa imong pagkabuotan, pagka-amazing, ug sa imong love.

Padayon ta, akong Lab².

Love always,
Cesar
"""

slow_print(final_message.strip(), delay=0.06)

# End
slow_print("\n(Pindota ang Enter kung humana ka basa)")
input()
