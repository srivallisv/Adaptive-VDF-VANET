import time

from fog.fog_node import FogNode

fog = FogNode("FOG_001")

print("\n")

# ======================================================
# Periodic Authentication
# ======================================================

packet = fog.periodic_authentication(
    delay_parameter=1850,
    vehicles_present=35
)

print("\nGenerated Packet:\n")

print(packet)

print("\n")

print("Waiting 5 seconds...")

time.sleep(5)

packet = fog.periodic_authentication(
    delay_parameter=2200,
    vehicles_present=42
)

print("\nSecond Attempt:")

print(packet)

print("\n")

# ======================================================
# Event Trigger
# ======================================================

packet = fog.event_trigger_authentication(
    vehicle_id="V001",
    delay_parameter=2100
)

print("\nGenerated Packet:\n")

print(packet)