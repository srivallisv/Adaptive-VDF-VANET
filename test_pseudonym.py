from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

ca = CertificateAuthority()

vehicle = Vehicle("V001")

vehicle.register(ca)

print("\nAssigned Pseudonyms:")

for p in vehicle.pseudonyms:
    print(p)

print("\nCurrent :", vehicle.current_pseudonym)

print("\nRotating...\n")

vehicle.rotate_pseudonym()

print("\nCurrent :", vehicle.current_pseudonym)