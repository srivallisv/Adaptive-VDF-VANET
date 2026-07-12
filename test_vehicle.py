from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle


# Create Certificate Authority
ca = CertificateAuthority()

# Create two vehicles
vehicle1 = Vehicle("V001")
vehicle2 = Vehicle("V002")

# Register vehicles
vehicle1.register(ca)
vehicle2.register(ca)

print()

# Vehicle 1 creates a secure message
packet = vehicle1.create_message(
    "Accident ahead. Slow down!"
)

# Vehicle 2 receives and verifies it
vehicle2.receive_message(packet, ca)