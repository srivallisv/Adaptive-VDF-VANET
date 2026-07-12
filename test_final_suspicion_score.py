from fog.suspicion_score import SuspicionScore

score = SuspicionScore()

print("==============================")
print("FINAL SUSPICION SCORE TEST")
print("==============================")

vdf = 0.25
spatial = 0.45
temporal = 0.20
history = 0.26

final_score = score.calculate_final_score(
    vdf,
    spatial,
    temporal,
    history
)

print(f"VDF Score       : {vdf}")
print(f"Spatial Score   : {spatial}")
print(f"Temporal Score  : {temporal}")
print(f"History Score   : {history}")
print("------------------------------")
print(f"Final Score     : {final_score}")