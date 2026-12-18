import random


def generate(data):
    members = random.choice([20, 25, 50])
    electric = random.randint(4, members - 4)
    standard = members - electric
    data["params"].update(
        members=members,
        electric=electric,
        standard=standard,
        day_electric=random.randint(1, standard - 1),
        day_standard=random.randint(5, 20),
    )
    data["correct_answers"]["percent"] = 100 * electric // members
