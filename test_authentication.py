from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

# Start Certificate Authority
ca = CertificateAuthority()

print("=" * 60)
print("        VANET AUTHENTICATION SYSTEM")
print("=" * 60)

# Create Vehicles
vehicle1 = Vehicle("V001")
vehicle2 = Vehicle("V002")

# Register Vehicles
vehicle1.register(ca)
vehicle2.register(ca)

print("\n" + "=" * 60)

# Vehicle 1 sends a message
packet = vehicle1.create_message(
    "Accident ahead. Reduce your speed."
)

# Vehicle 2 receives it
vehicle2.receive_message(packet, ca)

print("\n" + "=" * 60)

# Rotate pseudonym
vehicle1.rotate_pseudonym()

print("\nVehicle 1 sends another message...\n")

packet = vehicle1.create_message(
    "Traffic congestion ahead."
)

vehicle2.receive_message(packet, ca)

print("\n" + "=" * 60)