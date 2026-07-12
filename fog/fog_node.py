import time

from fog.vdf import AdaptiveVDF
from fog.challenge import ChallengeGenerator
from fog.adaptive_model import AdaptiveDifficultyModel

from utils.crypto_config import VDF_MODULUS



class FogNode:

    """
    Fog Node responsibilities:

    1. Generate periodic authentication challenges
    2. Generate event-triggered authentication challenges
    3. Calculate adaptive VDF difficulty
    4. Verify vehicle VDF responses
    """


    PERIODIC_INTERVAL = 100



    def __init__(self, fog_id):


        self.fog_id = fog_id


        self.challenge_generator = ChallengeGenerator(
            fog_id
        )


        self.last_periodic_time = 0


        self.current_periodic_challenge = None



        # VDF verification module

        self.vdf = AdaptiveVDF(
            VDF_MODULUS
        )



        # Threat-aware adaptive model

        self.adaptive_model = AdaptiveDifficultyModel()



    # ======================================================
    # ADAPTIVE DELAY CALCULATION
    # ======================================================


    def calculate_adaptive_delay(

            self,

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

    ):


        result = self.adaptive_model.calculate_delay_parameter(

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

        )


        print("\nAdaptive VDF Calculation")

        print("------------------------")

        print(
            "Traffic Density :",
            result["traffic_density"]
        )


        print(
            "Threat Level :",
            result["threat_level"]
        )


        print(
            "Vehicle Speed :",
            result["vehicle_speed"]
        )


        print(
            "Difficulty Index :",
            result["difficulty_index"]
        )


        print(
            "Delay Parameter T :",
            result["delay_parameter"]
        )


        print(
            "Difficulty Category :",
            result["category"]
        )



        return result["delay_parameter"]





    # ======================================================
    # PERIODIC AUTHENTICATION
    # ======================================================


    def periodic_authentication(

            self,

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

    ):


        current_time = time.time()



        if number_of_vehicles <= 0:

            return None



        # Calculate adaptive T

        delay_parameter = self.calculate_adaptive_delay(

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

        )



        # Generate challenge every 100 seconds

        if (

            self.current_periodic_challenge is None

            or

            current_time - self.last_periodic_time
            >= self.PERIODIC_INTERVAL

        ):


            self.current_periodic_challenge = (

                self.challenge_generator
                .generate_periodic_parameters(

                    delay_parameter

                )

            )


            self.last_periodic_time = current_time




        packet = {


            "packet_type":

            "AUTH_REQUEST",



            "mode":

            "PERIODIC",



            "broadcast":

            True,



            "sender":

            self.fog_id,



            "receiver":

            "ALL_VEHICLES",



            "payload":

            self.current_periodic_challenge

        }



        print(
            "\nPERIODIC AUTHENTICATION CREATED"
        )


        print(
            "Delay Parameter :",
            delay_parameter
        )


        print(
            "Broadcasting to all vehicles"
        )



        return packet





    # ======================================================
    # EVENT TRIGGERED AUTHENTICATION
    # ======================================================


    def event_trigger_authentication(

            self,

            vehicle_id,

            message_type,

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

    ):



        # Calculate adaptive T

        delay_parameter = self.calculate_adaptive_delay(

            number_of_vehicles,

            road_length,

            suspicious_vehicles,

            total_vehicles,

            average_speed

        )



        challenge = (

            self.challenge_generator
            .generate_event_parameters(

                delay_parameter

            )

        )



        challenge["message_type"] = message_type



        packet = {


            "packet_type":

            "AUTH_REQUEST",



            "mode":

            "EVENT",



            "broadcast":

            False,



            "sender":

            self.fog_id,



            "receiver":

            vehicle_id,



            "payload":

            challenge

        }



        print(
            "\nEVENT AUTHENTICATION CREATED"
        )


        print(
            "Vehicle :",
            vehicle_id
        )


        print(
            "Delay Parameter :",
            delay_parameter
        )


        print(
            "Message :",
            message_type
        )



        return packet





    # ======================================================
    # VDF RESPONSE VERIFICATION
    # ======================================================


    def verify_auth_response(

            self,

            auth_response,

            auth_request

    ):


        parameters = auth_request["payload"]



        challenge = auth_response["challenge"]


        received_output = auth_response["vdf_output"]



        delay_parameter = parameters[

            "delay_parameter"

        ]



        print(
            "\nFog verifying AUTH_RESPONSE"
        )


        print(
            "Vehicle :",
            auth_response["vehicle_id"]
        )



        valid = self.vdf.verify(

            challenge,

            delay_parameter,

            received_output

        )



        if valid:


            print(
                "VDF verification successful"
            )


            print(
                "Vehicle authenticated"
            )


            return True



        else:


            print(
                "VDF verification failed"
            )


            print(
                "Vehicle rejected"
            )


            return False