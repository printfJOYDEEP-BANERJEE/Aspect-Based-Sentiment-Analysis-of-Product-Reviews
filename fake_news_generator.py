import random

subjects =["Shahrukh Khan","Virat Kohli","Nirmala Sitharaman",'A Mumbai Cat','A Group of Monkeys','Prime Minister Modi','Auto Rickshaw Driver from Delhi']

actiond = ['sleep','dances','cancels','eats','declares war','orders','celebrates']

places = ['at Red Fort','in Mumbai local train','a plote of samosa','inside parliament','at Ganga Ghat','during IPL Match','at India Gate']

print("Welcome to FAKE NEWS GENERATOR")

while True:
    subject = random.choice(subjects)
    action = random.choice(actiond)
    place = random.choice(places)

    print(f" Today's BREAKING NEWS: \n{subject} {action} {place}")

    user_ip = input("DO YOU WANT ANOTHER FAKE NEWS ? (YES/NO)")
    if (user_ip.lower() == "no"):
        break
    else: continue
    
print("Thanks for using our service..")