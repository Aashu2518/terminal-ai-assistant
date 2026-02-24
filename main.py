import datetime
import random

def save_note():
    note=input("Write note: ")
    open("notes.txt","a").write(note+"\n")
    print("Saved")

def show_notes():
    try:
        print(open("notes.txt").read())
    except:
        print("No notes")

def calculator():
    a=float(input("First: "))
    b=float(input("Second: "))
    print("Sum:",a+b)

def joke():
    jokes=[
        "Why do programmers hate nature? Too many bugs.",
        "Why Python? Because snake case.",
        "Debugging: Removing needles from haystack."
    ]
    print(random.choice(jokes))

while True:
    print("""
1.Chat
2.Time
3.Calculator
4.Save Notes
5.View Notes
6.Joke
7.Exit
""")

    c=input("Choice: ")

    if c=="1":
        print("Hello! I am your assistant.")
    elif c=="2":
        print(datetime.datetime.now())
    elif c=="3":
        calculator()
    elif c=="4":
        save_note()
    elif c=="5":
        show_notes()
    elif c=="6":
        joke()
    else:
        break
