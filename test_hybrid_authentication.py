from fog.fog_node import FogNode
from rsu.rsu import RSU
from authentication.vehicle import Vehicle


print("\n===================================")
print("HYBRID VANET AUTHENTICATION TEST")
print("===================================")



# -------------------------------------------------
# Create Fog Node
# -------------------------------------------------

fog = FogNode("FOG_001")


# -------------------------------------------------
# Create RSU
# -------------------------------------------------

rsu = RSU("RSU_001")


# -------------------------------------------------
# Create Vehicles
# -------------------------------------------------

vehicle1 = Vehicle("V001")


vehicle2 = Vehicle("V002")



# -------------------------------------------------
# TEST 1: PERIODIC AUTHENTICATION
# -------------------------------------------------

print("\n\nTEST 1 : PERIODIC AUTHENTICATION")


periodic_packet = fog.periodic_authentication(

    delay_parameter=1850,

    vehicles_present=2

)


print("\nFog Generated Packet:")

print(periodic_packet)



rsu.broadcast_periodic_challenge(
    periodic_packet
)



# -------------------------------------------------
# TEST 2: VEHICLE REQUESTS COMMUNICATION
# -------------------------------------------------

print("\n\nTEST 2 : EVENT TRIGGER")


communication_request = vehicle1.request_communication(

    message_type="ACCIDENT_WARNING",

    delay_parameter=2200

)



print("\nVehicle Request:")

print(communication_request)



# -------------------------------------------------
# RSU FORWARDS REQUEST
# -------------------------------------------------

event_packet = rsu.forward_authentication_request(

    communication_request,

    fog

)



print("\nFog Generated Event Packet:")

print(event_packet)