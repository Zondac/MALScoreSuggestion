frieren_scoreobj = {
    "10": 463993,
    "9": 219922,
    "8": 97169,
    "7": 31436,
    "6": 10525,
    "5": 5599,
    "4": 2481,
    "3": 1343,
    "2": 1638,
    "1": 27761
}

sba_scoreobj = {
    "10": 64793,
    "9": 5726,
    "8": 2667,
    "7": 945,
    "6": 258,
    "5": 181,
    "4": 110,
    "3": 97,
    "2": 228,
    "1": 3525
}

def calculate_score(scoreboard):
    highest_amount = max(scoreboard.values())
    highest = list(scoreboard.keys())[list(scoreboard.values()).index(highest_amount)]
    lowest_amount = min(scoreboard.values())
    lowest = list(scoreboard.keys())[list(scoreboard.values()).index(lowest_amount)]

    score_prediction_ratio_1 = scoreboard[lowest]/ scoreboard[str(int(lowest) + 1)]
    score_prediction_ratio_2 = scoreboard[str(int(lowest) + 1)] / scoreboard[str(int(lowest) + 2)]
    smoothed_score_prediction_ratio = (score_prediction_ratio_1 + score_prediction_ratio_2)/2

    for key, value in scoreboard.items():
        if int(key) < int(lowest):
            scoreboard[key] = int(round(scoreboard[str(int(key) + 1)] * smoothed_score_prediction_ratio, 0))

    sum = 0
    for _, value in scoreboard.items():
        sum += value

    score = 0
    for key, value in scoreboard.items():
        score += int(key) * (value/sum)

    return round(score, 2)

print(calculate_score(sba_scoreobj))
print(calculate_score(frieren_scoreobj))