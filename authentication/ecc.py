from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature


class ECC:
    """
    Handles all ECC cryptographic operations.
    """

    @staticmethod
    def generate_key_pair():
        """
        Generate ECC private and public keys.
        """
        private_key = ec.generate_private_key(ec.SECP256R1())
        public_key = private_key.public_key()

        return private_key, public_key

    @staticmethod
    def sign_data(private_key, data):
        """
        Sign any data using the private key.
        """

        if isinstance(data, str):
            data = data.encode("utf-8")

        signature = private_key.sign(
            data,
            ec.ECDSA(hashes.SHA256())
        )

        return signature

    @staticmethod
    def verify_signature(public_key, data, signature):
        """
        Verify a digital signature.
        """

        if isinstance(data, str):
            data = data.encode("utf-8")

        try:
            public_key.verify(
                signature,
                data,
                ec.ECDSA(hashes.SHA256())
            )
            return True

        except InvalidSignature:
            return False

    @staticmethod
    def serialize_public_key(public_key):
        """
        Convert a public key into PEM format.
        """

        pem = public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        )

        return pem.decode("utf-8")

    @staticmethod
    def deserialize_public_key(pem_key):
        """
        Convert PEM text back into a public key.
        """

        if isinstance(pem_key, str):
            pem_key = pem_key.encode("utf-8")

        public_key = serialization.load_pem_public_key(pem_key)

        return public_key