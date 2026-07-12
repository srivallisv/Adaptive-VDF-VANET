from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

ca = CertificateAuthority()

vehicle1 = Vehicle("V001")
vehicle2 = Vehicle("V002")

vehicle1.register(ca)
vehicle2.register(ca)

packet = vehicle1.create_message(
    "Emergency braking."
)

print("\nOriginal Vehicle ID:")
print(packet["certificate"].vehicle_id)

# Hacker changes certificate
packet["certificate"].vehicle_id = "V999"

print("\nTampered Vehicle ID:")
print(packet["certificate"].vehicle_id)

print("\nVehicle 2 Verification:")

vehicle2.receive_message(packet, ca)