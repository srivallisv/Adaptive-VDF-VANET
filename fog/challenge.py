import hashlib
import secrets
from datetime import datetime


class ChallengeGenerator:
    """
    Generates challenge parameters for Adaptive VDF.

    Periodic:
        One common challenge parameter set
        is broadcast to all vehicles.

    Event:
        Unique challenge parameter set
        generated for one vehicle.
    """

    def __init__(self, fog_id):

        self.fog_id = fog_id


    # =====================================================
    # Generate Periodic Parameters
    # =====================================================

    def generate_periodic_parameters(
        self,
        delay_parameter
    ):

        timestamp = datetime.now().isoformat()

        nonce = secrets.token_hex(16)

        return {

            "mode": "PERIODIC",

            "fog_id": self.fog_id,

            "timestamp": timestamp,

            "nonce": nonce,

            "delay_parameter": delay_parameter
        }


    # =====================================================
    # Generate Event Parameters
    # =====================================================

    def generate_event_parameters(
        self,
        delay_parameter
    ):

        timestamp = datetime.now().isoformat()

        nonce = secrets.token_hex(16)

        return {

            "mode": "EVENT",

            "fog_id": self.fog_id,

            "timestamp": timestamp,

            "nonce": nonce,

            "delay_parameter": delay_parameter
        }


    # =====================================================
    # Vehicle Generates Challenge
    # =====================================================

    @staticmethod
    def generate_vehicle_challenge(
        parameters,
        pseudonym
    ):

        challenge_string = (

            f"{parameters['fog_id']}|"
            f"{pseudonym}|"
            f"{parameters['timestamp']}|"
            f"{parameters['nonce']}"

        )


        challenge_hex = hashlib.sha256(
            challenge_string.encode()
        ).hexdigest()


        challenge_int = int(
            challenge_hex,
            16
        )


        return {

            "challenge_hex": challenge_hex,

            "challenge_int": challenge_int
        }