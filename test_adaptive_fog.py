from fog.fog_node import FogNode


print("\n===================================")
print("ADAPTIVE FOG NODE TEST")
print("===================================")



fog = FogNode(
    "FOG_001"
)



# Simulated VANET conditions

periodic_request = fog.periodic_authentication(

    number_of_vehicles=100,

    road_length=2,

    suspicious_vehicles=10,

    total_vehicles=100,

    average_speed=40

)



print("\nGenerated Periodic Challenge")

print(periodic_request)