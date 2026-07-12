from datetime import datetime, timedelta

from authentication.ecc import ECC
from authentication.certificate import DigitalCertificate
from authentication.pseudonym import PseudonymManager


class CertificateAuthority:
    """
    Trusted Certificate Authority (CA)
    Responsible for:
    1. Generating its own ECC key pair
    2. Registering vehicles
    3. Issuing digitally signed certificates
    4. Generating pseudonyms
    5. Verifying certificates
    """

    def __init__(self):

        # CA ECC Keys
        self.private_key, self.public_key = ECC.generate_key_pair()

        # Stores issued certificates
        self.registered_vehicles = {}

        # Stores Vehicle ID -> List of Pseudonyms
        self.pseudonym_database = {}

        # Certificate numbering
        self.certificate_counter = 1

    def register_vehicle(self, vehicle_id, public_key):
        """
        Registers a vehicle and issues
        a digitally signed certificate.
        """

        # Convert vehicle public key to text (PEM)
        public_key_pem = ECC.serialize_public_key(public_key)

        # Create certificate
        certificate = DigitalCertificate(
            certificate_id=f"CERT-{self.certificate_counter:06}",
            vehicle_id=vehicle_id,
            public_key_pem=public_key_pem,
            issued_at=datetime.now(),
            expires_at=datetime.now() + timedelta(days=365),
            issuer="VANET_CA"
        )

        # Sign certificate using CA private key
        certificate.signature = ECC.sign_data(
            self.private_key,
            certificate.get_certificate_data()
        )

        # Store certificate
        self.registered_vehicles[vehicle_id] = certificate

        # Generate pseudonyms
        pseudonyms = PseudonymManager.generate_pseudonyms()

        # Store mapping
        self.pseudonym_database[vehicle_id] = pseudonyms

        self.certificate_counter += 1

        return certificate, pseudonyms

    def verify_certificate(self, certificate):
        """
        Verify a certificate.
        """

        # Vehicle must be registered
        if certificate.vehicle_id not in self.registered_vehicles:
            return False

        # Certificate must not be expired
        if datetime.now() > certificate.expires_at:
            return False

        # Verify CA digital signature
        return ECC.verify_signature(
            self.public_key,
            certificate.get_certificate_data(),
            certificate.signature
        )

    def get_vehicle_pseudonyms(self, vehicle_id):
        """
        Returns all pseudonyms of a vehicle.
        """

        return self.pseudonym_database.get(vehicle_id, [])

    def get_real_vehicle(self, pseudonym):
        """
        Returns the real Vehicle ID
        corresponding to a pseudonym.
        """

        for vehicle_id, pseudonyms in self.pseudonym_database.items():

            if pseudonym in pseudonyms:
                return vehicle_id

        return None