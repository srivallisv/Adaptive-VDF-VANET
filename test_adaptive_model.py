from fog.adaptive_model import AdaptiveDifficultyModel


model = AdaptiveDifficultyModel()



result = model.calculate_delay_parameter(

    number_of_vehicles=100,

    road_length=2,

    suspicious_vehicles=10,

    total_vehicles=100,

    vehicle_speed=40

)



print("\nAdaptive VDF Result")
print("----------------------")


for key, value in result.items():

    print(
        key,
        ":",
        value
    )