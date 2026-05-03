#1 --- import the random module
import random
from datetime import datetime
#2 ---create subjects
subjects = [
    "Shahrukh khan",
    "Virat Kohli",
    "A Mumbai cat",
    "Prime ministed modi",
    "Auto Rickshaw Driver from Delhi"
]

actions = [
    "launches",
    "cancles",
    "dances with",
    "eats",
    "declares war on",
    "orders",
    "celebrates"
]
places_or_things = [
    "At red fort",
    "in mumbai local train",
    "a plate of samosa",
    "at Ganga Ghat",
    "during IPL Match",
    "at India Gate"
]
templates = [
    "🚨 BREAKING NEWS: {subject} {action} {place} 😂",
    "🔥 EXCLUSIVE: {subject} suddenly {action} {place}",
    "😱 SHOCKING: {subject} secretly {action} {place}",
    "🤣 VIRAL NEWS: {subject} happily {action} {place}",
    "📢 TRENDING: {subject} officially {action} {place}"
]
#3 ---Start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places_or_things)
    template = random.choice(templates)

    headline = template.format(
        subject=subject,
        action=action,
        place=place
    )

    now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print(f"\n🕒 {now}")
    print(headline)

    with open("C:\\Users\\Admin\\Desktop\\Data science Course\\python Project\\headline.txt", "a") as file:
       file.write(f"{now} - {headline}\n")

    user_input = input("\n Do you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

    #print Goodbye message
print("\n Thanks for using the Fake news Headline Generator. Have a fun day")
