from fog.suspicion_manager import SuspicionManager

manager = SuspicionManager()

print("==============================")
print("SUSPICION MANAGER TEST")
print("==============================")

vehicles = [

    ("V001",0.20,0.30,0.10,0.10),

    ("V002",0.60,0.20,0.20,0.10),

    ("V003",0.55,0.70,0.20,0.30),

    ("V004",0.90,0.80,0.60,0.40)

]

for vehicle in vehicles:

    result = manager.evaluate_vehicle(

        vehicle[0],

        vehicle[1],

        vehicle[2],

        vehicle[3],

        vehicle[4]

    )

    print("\nVehicle :", result["vehicle_id"])

    print("Weights :", result["weights"])

    print("Suspicion Score :", result["suspicion_score"])

    print("Threshold :", result["threshold"])

manager.display_statistics()