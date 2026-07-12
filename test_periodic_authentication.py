from fog.fog_node import FogNode
from rsu.rsu import RSU

from authentication.vehicle import Vehicle
from authentication.certificate_authority import CertificateAuthority



print("\n===================================")
print("PERIODIC AUTHENTICATION TEST")
print("===================================")



# -----------------------------------
# Certificate Authority
# -----------------------------------

ca = CertificateAuthority()



# -----------------------------------
# Fog Node
# -----------------------------------

fog = FogNode(
    "FOG_001"
)



# -----------------------------------
# RSU
# -----------------------------------

rsu = RSU(
    "RSU_001"
)



# -----------------------------------
# Create Vehicles
# -----------------------------------

vehicles = [

    Vehicle("V001"),

    Vehicle("V002"),

    Vehicle("V003")

]



# -----------------------------------
# Register Vehicles
# -----------------------------------

print("\nREGISTERING VEHICLES")


for vehicle in vehicles:

    vehicle.register(ca)



# -----------------------------------
# Fog generates periodic challenge
# -----------------------------------

print("\nGENERATING PERIODIC CHALLENGE")


periodic_request = fog.periodic_authentication(

    delay_parameter=1000,

    vehicles_present=len(vehicles)

)



print("\nPeriodic Packet:")

print(periodic_request)



# -----------------------------------
# RSU broadcasts to vehicles
# -----------------------------------

print("\nRSU BROADCASTING")


broadcast_packets = []


# RSU broadcasts the SAME periodic challenge
# to all vehicles

broadcast_packet = rsu.broadcast_periodic_challenge(

    periodic_request

)



for vehicle in vehicles:

    broadcast_packets.append(
        broadcast_packet
    )



# -----------------------------------
# Vehicles solve VDF
# -----------------------------------

print("\nVEHICLES SOLVING VDF")



responses = []



for i, vehicle in enumerate(vehicles):


    response = vehicle.generate_auth_response(

        broadcast_packets[i]

    )


    responses.append(response)



# -----------------------------------
# Fog verifies responses
# -----------------------------------

print("\nFOG VERIFYING RESPONSES")



for response in responses:


    result = fog.verify_auth_response(

        response,

        periodic_request

    )


    print(

        "Authentication Result:",

        result

    )