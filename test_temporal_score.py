from fog.suspicion_score import SuspicionScore


score = SuspicionScore()

print("==============================")
print("TEMPORAL SCORE TEST")
print("==============================")

intervals = [

    100,
    105,
    98,
    102,
    95,
    101,
    99,
    100,
    97,
    103

]

result = score.calculate_temporal_score(
    intervals
)

print()

print("Mean Interval :", result["mean_interval"])

print("Standard Deviation :", result["standard_deviation"])

print("Coefficient of Variation :", result["cv"])

print("Temporal Score :", result["temporal_score"])