from fog.suspicion_score import SuspicionScore

score = SuspicionScore()

print("==============================")
print("SPATIAL SCORE TEST")
print("==============================")

result = score.calculate_spatial_score(

    previous_position=(100,50),

    current_position=(118,52),

    previous_speed=18,

    current_speed=20,

    previous_time=10,

    current_time=11

)

print()

print("Observed Distance :", result["observed_distance"])

print("Maximum Distance :", result["maximum_distance"])

print("Average Speed :", result["average_speed"])

print("Spatial Score :", result["spatial_score"])