from fog.fog_node import FogNode
from authentication.vehicle import Vehicle
from authentication.certificate_authority import CertificateAuthority



print("\n===================================")
print("ADAPTIVE EVENT AUTHENTICATION TEST")
print("===================================")



# Create CA

ca = CertificateAuthority()



# Create Fog Node

fog = FogNode(
    "FOG_001"
)



# Create vehicle

vehicle = Vehicle(
    "V001"
)



# Register vehicle

vehicle.register(ca)



# ======================================================
# VANET ENVIRONMENT CONDITIONS
# (temporary simulation values)
# Later these come from SUMO + OMNeT++
# ======================================================


number_of_vehicles = 150

road_length = 5

suspicious_vehicles = 15

total_vehicles = 150

average_speed = 35



# ======================================================
# Vehicle requests communication
# ======================================================


request = vehicle.request_communication(

    "ACCIDENT_WARNING",

    None

)



print("\nVehicle request created")



# ======================================================
# Fog generates EVENT challenge
# ======================================================


auth_request = fog.event_trigger_authentication(

    vehicle_id=vehicle.vehicle_id,

    message_type="ACCIDENT_WARNING",

    number_of_vehicles=number_of_vehicles,

    road_length=road_length,

    suspicious_vehicles=suspicious_vehicles,

    total_vehicles=total_vehicles,

    average_speed=average_speed

)



print("\nAUTH REQUEST")

print(auth_request)



# ======================================================
# Vehicle solves VDF
# ======================================================


auth_response = vehicle.generate_auth_response(

    auth_request

)



print("\nAUTH RESPONSE")

print(auth_response)



# ======================================================
# Fog verifies
# ======================================================


result = fog.verify_auth_response(

    auth_response,

    auth_request

)



print("\nFinal Authentication Result:")

print(result)