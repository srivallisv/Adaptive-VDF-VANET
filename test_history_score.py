from fog.suspicion_score import SuspicionScore


score = SuspicionScore()

print("==============================")
print("HISTORY SCORE TEST")
print("==============================")

for events in [0, 1, 3, 5, 10]:

    result = score.calculate_history_score(events)

    print(
        f"Suspicious Events = {events}"
        f" -> History Score = {result}"
    )