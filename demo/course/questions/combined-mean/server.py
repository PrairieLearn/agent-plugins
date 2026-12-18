import random


def generate(data):
    north = random.choice([4, 8, 12])
    hill = 20 - north
    short = random.randint(6, 12)
    long = random.randint(16, 25)
    total = north * short + hill * long
    data["params"].update(
        north=north, hill=hill, short=short, long=long, rides=north + hill
    )
    data["correct_answers"]["total"] = total
    data["correct_answers"]["mean"] = total / (north + hill)
