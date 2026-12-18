import random


def generate(data):
    times = random.sample(range(6, 31), 5)
    data["params"]["times"] = ", ".join(map(str, times[:-1])) + f", and {times[-1]}"
    data["params"]["total"] = sum(times)
    data["correct_answers"]["mean"] = sum(times) / len(times)
