from authentication.certificate_authority import CertificateAuthority
from authentication.vehicle import Vehicle

ca = CertificateAuthority()

vehicle1 = Vehicle("V001")
vehicle2 = Vehicle("V002")
vehicle3 = Vehicle("V003")   # Not registered

vehicle1.register(ca)
vehicle2.register(ca)

print("\nVehicle 3 is NOT registered.\n")

try:
    packet = vehicle3.create_message(
        "Fake emergency message."
    )

    vehicle2.receive_message(packet, ca)

except Exception as e:
    print("Exception:", e)