import hashlib

from fog.vdf import AdaptiveVDF

from utils.crypto_config import VDF_MODULUS



class VehicleVDFSolver:


    def __init__(self):

        self.vdf = AdaptiveVDF(
            VDF_MODULUS
        )



    def generate_challenge(
            self,
            fog_id,
            vehicle_id,
            timestamp,
            nonce
    ):


        data = (

            f"{fog_id}|"
            f"{vehicle_id}|"
            f"{timestamp}|"
            f"{nonce}"

        )


        hash_value = hashlib.sha256(
            data.encode()
        ).hexdigest()


        return int(
            hash_value,
            16
        )



    def solve(
            self,
            challenge,
            delay_parameter
    ):


        output = self.vdf.evaluate(

            challenge,

            delay_parameter

        )


        return output