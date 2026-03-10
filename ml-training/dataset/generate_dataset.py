import random
import csv

items = [
"চাল","আলু","ডিম","পেঁয়াজ","ডাল",
"চিনি","লবণ","তেল","ময়দা","গম"
]

units = [
"কেজি","টা","লিটার"
]

actions_add = [
"যোগ করো","দাও","রাখো","স্টকে যোগ করো"
]

actions_remove = [
"কমাও","বাদ দাও","স্টক কমাও"
]

rows = []

for i in range(3000):

    quantity = random.randint(1,20)

    item = random.choice(items)

    unit = random.choice(units)

    action = random.choice(actions_add + actions_remove)

    text = f"{quantity} {unit} {item} {action}"

    if action in actions_add:
        intent = "ADD"
    else:
        intent = "REMOVE"

    rows.append([text,intent])

with open("commands.csv","w",newline="",encoding="utf8") as f:

    writer = csv.writer(f)

    writer.writerow(["text","intent"])

    writer.writerows(rows)

print("Dataset generated")