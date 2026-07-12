from fog.fog_node import FogNode
from rsu.rsu import RSU

from authentication.vehicle import Vehicle
from authentication.certificate_authority import CertificateAuthority



print("\n===================================")
print("COMPLETE VANET AUTHENTICATION TEST")
print("===================================")



# CA

ca = CertificateAuthority()



# Fog

fog = FogNode(
    "FOG_001"
)



# RSU

rsu = RSU(
    "RSU_001"
)



# Vehicle

vehicle = Vehicle(
    "V001"
)



# ------------------------------
# Registration
# ------------------------------

vehicle.register(ca)



# ------------------------------
# Request Communication
# ------------------------------

vehicle_request = vehicle.request_communication(

    "ACCIDENT_WARNING",

    1000

)



# ------------------------------
# RSU -> Fog
# ------------------------------

auth_request = rsu.forward_authentication_request(

    vehicle_request,

    fog

)



# ------------------------------
# Fog -> Vehicle
# ------------------------------

auth_response = vehicle.generate_auth_response(

    auth_request

)



print("\nAUTH RESPONSE")

print(auth_response)



# ------------------------------
# Vehicle -> Fog Verification
# ------------------------------

result = fog.verify_auth_response(

    auth_response,

    auth_request

)



print("\nFINAL RESULT")

print(
    "Authenticated :",
    result
)