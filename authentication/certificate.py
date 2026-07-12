class DigitalCertificate:
    """
    Represents a digital certificate issued by the Certificate Authority.
    """

    def __init__(
        self,
        certificate_id,
        vehicle_id,
        public_key_pem,
        issued_at,
        expires_at,
        issuer,
        signature=None
    ):
        self.certificate_id = certificate_id
        self.vehicle_id = vehicle_id
        self.public_key_pem = public_key_pem
        self.issued_at = issued_at
        self.expires_at = expires_at
        self.issuer = issuer
        self.signature = signature

    def get_certificate_data(self):
        """
        Returns the certificate data that will be digitally signed.
        """

        return (
            f"{self.certificate_id}|"
            f"{self.vehicle_id}|"
            f"{self.public_key_pem}|"
            f"{self.issued_at.isoformat()}|"
            f"{self.expires_at.isoformat()}|"
            f"{self.issuer}"
        )

    def __str__(self):
        return (
            f"\nCertificate ID : {self.certificate_id}\n"
            f"Vehicle ID     : {self.vehicle_id}\n"
            f"Issuer         : {self.issuer}\n"
            f"Issued At      : {self.issued_at}\n"
            f"Expires At     : {self.expires_at}"
        )