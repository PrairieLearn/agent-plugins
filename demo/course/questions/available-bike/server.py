import random


def generate(data):
    days = random.choice([20, 25, 50])
    empty = random.randint(1, days // 2)
    data["params"].update(days=days, empty=empty, available=days - empty)
    data["correct_answers"]["percent"] = 100 * (days - empty) // days
