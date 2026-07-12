from fog.challenge import ChallengeGenerator


generator = ChallengeGenerator("FOG_001")


# =====================================================
# PERIODIC CHALLENGE
# =====================================================

print("\n==============================")
print("PERIODIC CHALLENGE")
print("==============================")


periodic_parameters = generator.generate_periodic_parameters(
    delay_parameter=1850
)


print("\nBroadcast Parameters:")

for key, value in periodic_parameters.items():
    print(f"{key}: {value}")



# Two vehicles receiving the same periodic parameters

vehicle1 = ChallengeGenerator.generate_vehicle_challenge(
    periodic_parameters,
    "PSN_VEHICLE_001"
)


vehicle2 = ChallengeGenerator.generate_vehicle_challenge(
    periodic_parameters,
    "PSN_VEHICLE_002"
)


print("\nVehicle 1 Challenge:")
print(vehicle1)


print("\nVehicle 2 Challenge:")
print(vehicle2)



# =====================================================
# EVENT CHALLENGE
# =====================================================


print("\n==============================")
print("EVENT CHALLENGE")
print("==============================")


event_parameters = generator.generate_event_parameters(
    delay_parameter=2200
)


print("\nEvent Parameters:")

for key, value in event_parameters.items():
    print(f"{key}: {value}")


vehicle_event = ChallengeGenerator.generate_vehicle_challenge(
    event_parameters,
    "PSN_VEHICLE_001"
)


print("\nEvent Vehicle Challenge:")
print(vehicle_event)