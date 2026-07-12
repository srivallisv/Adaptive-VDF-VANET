from authentication.certificate_authority import CertificateAuthority
from authentication.ecc import ECC

# Start CA
ca = CertificateAuthority()

print("Certificate Authority Started\n")

# Vehicle generates keys
private_key, public_key = ECC.generate_key_pair()

# Register vehicle
certificate = ca.register_vehicle(
    "V001",
    public_key
)

print(certificate)

# Verify certificate
valid = ca.verify_certificate(certificate)

print("\nCertificate Valid :", valid)