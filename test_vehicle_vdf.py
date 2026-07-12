from fog.fog_node import FogNode
from rsu.rsu import RSU

from authentication.vehicle import Vehicle
from authentication.certificate_authority import CertificateAuthority



print("\n===================================")
print("VEHICLE VDF RESPONSE TEST")
print("===================================")



# -------------------------------------------------
# Create Certificate Authority
# -------------------------------------------------

ca = CertificateAuthority()



# -------------------------------------------------
# Create Fog Node
# -------------------------------------------------

fog = FogNode("FOG_001")



# -------------------------------------------------
# Create RSU
# -------------------------------------------------

rsu = RSU("RSU_001")



# -------------------------------------------------
# Create Vehicle
# -------------------------------------------------

vehicle = Vehicle("V001")



# -------------------------------------------------
# Vehicle Registration
# -------------------------------------------------

print("\nSTEP 0 : VEHICLE REGISTRATION")


vehicle.register(ca)



# -------------------------------------------------
# Vehicle requests communication
# -------------------------------------------------

print("\nSTEP 1 : VEHICLE REQUEST")


vehicle_request = vehicle.request_communication(

    message_type="ACCIDENT_WARNING",

    delay_parameter=1000

)



# -------------------------------------------------
# RSU forwards request to Fog
# -------------------------------------------------

print("\nSTEP 2 : RSU FORWARDING")


auth_request = rsu.forward_authentication_request(

    vehicle_request,

    fog

)



print("\nFog Challenge Packet:")

print(auth_request)



# -------------------------------------------------
# Vehicle solves VDF
# -------------------------------------------------

print("\nSTEP 3 : VEHICLE SOLVING VDF")


response = vehicle.generate_auth_response(

    auth_request

)



# -------------------------------------------------
# Display response
# -------------------------------------------------

print("\nSTEP 4 : AUTH RESPONSE")


print(response)