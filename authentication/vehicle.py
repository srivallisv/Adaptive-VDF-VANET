from authentication.ecc import ECC
from authentication.vdf_solver import VehicleVDFSolver


class Vehicle:
    """
    Represents a vehicle in the VANET.
    """

    def __init__(self, vehicle_id):

        self.vehicle_id = vehicle_id

        # Generate ECC Key Pair
        self.private_key, self.public_key = ECC.generate_key_pair()

        # Assigned by Certificate Authority
        self.certificate = None

        # Assigned by Certificate Authority
        self.pseudonyms = []

        # Current active pseudonym
        self.current_pseudonym = None

        # VDF Solver for authentication
        self.vdf_solver = VehicleVDFSolver()


    def register(self, certificate_authority):
        """
        Register the vehicle with the Certificate Authority.
        """

        self.certificate, self.pseudonyms = certificate_authority.register_vehicle(
            self.vehicle_id,
            self.public_key
        )

        self.current_pseudonym = self.pseudonyms[0]

        print(f"\n{self.vehicle_id} registered successfully.")
        print(f"Certificate ID : {self.certificate.certificate_id}")
        print(f"Current Pseudonym : {self.current_pseudonym}")


    def rotate_pseudonym(self):
        """
        Rotate to the next available pseudonym.
        """

        if len(self.pseudonyms) <= 1:
            return

        self.pseudonyms.append(self.pseudonyms.pop(0))

        self.current_pseudonym = self.pseudonyms[0]

        print(f"Pseudonym rotated to : {self.current_pseudonym}")


    def create_message(self, message):
        """
        Create a secure packet for transmission.
        """

        # Vehicle must be registered
        if self.certificate is None:
            raise Exception(
                f"Vehicle {self.vehicle_id} is not registered with the Certificate Authority."
            )


        signature = ECC.sign_data(
            self.private_key,
            message
        )


        packet = {

            "pseudonym": self.current_pseudonym,

            "message": message,

            "signature": signature,

            "certificate": self.certificate
        }


        return packet



    def receive_message(self, packet, certificate_authority):
        """
        Receive and authenticate a packet.
        """


        # Check whether certificate exists

        if packet.get("certificate") is None:

            print("\nNo certificate attached.")

            print("Rejecting message.")

            return False



        certificate = packet["certificate"]


        print(f"\nReceived packet from {packet['pseudonym']}")



        # Verify certificate

        if not certificate_authority.verify_certificate(certificate):

            print("Certificate verification failed.")

            return False



        print("Certificate verified successfully.")



        # Extract sender public key

        sender_public_key = ECC.deserialize_public_key(
            certificate.public_key_pem
        )



        # Verify signature

        valid = ECC.verify_signature(

            sender_public_key,

            packet["message"],

            packet["signature"]

        )



        if valid:

            print("Message signature verified.")

            print("Message:", packet["message"])


        else:

            print("Message signature verification failed.")



        return valid



    def request_communication(
            self,
            message_type,
            delay_parameter
    ):

        """
        Vehicle requests authentication
        before sending a message.
        """


        request = {


            "vehicle_id":
            self.vehicle_id,


            "pseudonym":
            self.current_pseudonym,


            "message_type":
            message_type,


            "delay_parameter":
            delay_parameter

        }


        print("\nVehicle requesting communication")

        print("Vehicle :", self.vehicle_id)

        print("Message :", message_type)


        return request



    def generate_auth_response(
            self,
            auth_request
    ):

        """
        Solve VDF challenge received from Fog Node
        and create authentication response.
        """


        parameters = auth_request["payload"]



        # Generate SHA256 challenge

        challenge = self.vdf_solver.generate_challenge(

            parameters["fog_id"],

            self.vehicle_id,

            parameters["timestamp"],

            parameters["nonce"]

        )



        # Solve VDF

        result = self.vdf_solver.solve(

            challenge,

            parameters["delay_parameter"]

        )



        response = {


            "packet_type":

            "AUTH_RESPONSE",



            "vehicle_id":

            self.vehicle_id,



            "pseudonym":

            self.current_pseudonym,



            "challenge":

            challenge,



            "vdf_output":

            result,



            "mode":

            parameters["mode"]

        }



        print("\nAUTH_RESPONSE generated")

        print("Vehicle :", self.vehicle_id)

        print("Mode :", parameters["mode"])


        return response