from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

ca = CertificateAuthority()

vehicle = Vehicle("V001")

vehicle.register(ca)

print("\nInitial Pseudonym:")
print(vehicle.current_pseudonym)

for i in range(5):

    vehicle.rotate_pseudonym()

    print(vehicle.current_pseudonym)