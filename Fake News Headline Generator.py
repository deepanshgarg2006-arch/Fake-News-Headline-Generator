# 1- import the random module
import random

# 2 - create subjects
subjects = [
    "Virat Kohli"
    "Shahrukh Khan"
    "Nirmala Sitaraman"
    "A group of monkeys"
    "Prime Minister Modi"
    "Chole Bhature"
    "Salman Khan"
]

actions = [
    "bats"
    "acts"
    "budgets"
    "screams"
    "rules"
    "delicious"
    "acts"
]

places_or_things = [
    "at Red Fort"
    "in Mumbai Local Train"
    "a palte of samosa"
    "inside parliament"
    "at Ganga Ghat"
    "during IPL Match"
    "at India Gate"
]

# 3 start the headline generation loop 
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    places_or_things = random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject} {action} {places_or_things}"
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower
    if user_input == "no":
        break

#print goodbye message
print("\nThanks for using the Fake News Headline Generator. Have a good day")