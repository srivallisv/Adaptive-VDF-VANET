from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

ca = CertificateAuthority()

vehicle1 = Vehicle("V001")
vehicle2 = Vehicle("V002")

vehicle1.register(ca)
vehicle2.register(ca)

packet = vehicle1.create_message(
    "Accident ahead."
)

print("\nMessage Before Tampering:")
print(packet["message"])

# Hacker changes message
packet["message"] = "Road is completely clear."

print("\nMessage After Tampering:")
print(packet["message"])

print("\nVehicle 2 Verification:")

vehicle2.receive_message(packet, ca)