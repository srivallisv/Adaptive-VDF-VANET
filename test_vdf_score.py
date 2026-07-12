from fog.suspicion_score import SuspicionScore


score = SuspicionScore()


print("==============================")
print("VDF SCORE TEST")
print("==============================")


# Vehicle A

result1 = score.calculate_vdf_score(
    actual_time=1.0,
    expected_time=0.8
)


print(
    "Vehicle A VDF Score:",
    result1
)



# Vehicle B

result2 = score.calculate_vdf_score(
    actual_time=4.2,
    expected_time=4.0
)


print(
    "Vehicle B VDF Score:",
    result2
)