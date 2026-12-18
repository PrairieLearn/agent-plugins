import random


def generate(data):
    times = random.sample(range(5, 41), 6)
    ordered = sorted(times)
    lower, upper = ordered[2:4]
    data["params"]["times"] = ", ".join(map(str, times[:-1])) + f", and {times[-1]}"
    data["params"]["ordered"] = ", ".join(map(str, ordered))
    data["params"]["lower"] = lower
    data["params"]["upper"] = upper
    data["correct_answers"]["median"] = (lower + upper) / 2
