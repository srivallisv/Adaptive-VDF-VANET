class AdaptiveDifficultyModel:
    """
    Adaptive Threat-Aware VDF Difficulty Model

    Computes the delay parameter (T) using:

    1. Traffic Density
    2. Threat Level
    3. Vehicle Speed
    """

    def __init__(
        self,
        t_min=500,
        t_max=3000,
        d_min=0,
        d_max=100,
        s_min=0,
        s_max=120
    ):

        self.t_min = t_min
        self.t_max = t_max

        self.d_min = d_min
        self.d_max = d_max

        self.s_min = s_min
        self.s_max = s_max

    # --------------------------------------------------
    # Traffic Density
    # D = Number of Vehicles / Road Length
    # --------------------------------------------------

    def calculate_density(self, number_of_vehicles, road_length):

        if road_length <= 0:
            raise ValueError("Road length must be greater than zero.")

        return number_of_vehicles / road_length

    # --------------------------------------------------
    # Threat Level
    # L = Suspicious Vehicles / Total Vehicles
    # --------------------------------------------------

    def calculate_threat_level(
        self,
        suspicious_vehicles,
        total_vehicles
    ):

        if total_vehicles <= 0:
            return 0

        return suspicious_vehicles / total_vehicles

    # --------------------------------------------------
    # Normalization
    # --------------------------------------------------

    def normalize_density(self, density):

        density = max(self.d_min, min(density, self.d_max))

        return (
            (density - self.d_min)
            /
            (self.d_max - self.d_min)
        )

    def normalize_threat(self, threat):

        threat = max(0, min(threat, 1))

        return threat

    def normalize_speed(self, speed):

        speed = max(self.s_min, min(speed, self.s_max))

        return (
            (speed - self.s_min)
            /
            (self.s_max - self.s_min)
        )

    # --------------------------------------------------
    # Main Difficulty Calculation
    # --------------------------------------------------

    def calculate_delay_parameter(
        self,
        number_of_vehicles,
        road_length,
        suspicious_vehicles,
        total_vehicles,
        vehicle_speed
    ):

        density = self.calculate_density(
            number_of_vehicles,
            road_length
        )

        threat = self.calculate_threat_level(
            suspicious_vehicles,
            total_vehicles
        )

        Dn = self.normalize_density(density)
        Ln = self.normalize_threat(threat)
        Sn = self.normalize_speed(vehicle_speed)

        difficulty_index = (
            (0.45 * Dn)
            +
            (0.35 * Ln)
            +
            (0.20 * (1 - Sn))
        )

        T = self.t_min + (
            (self.t_max - self.t_min)
            * difficulty_index
        )

        if difficulty_index < 0.30:
            category = "Easy"

        elif difficulty_index < 0.70:
            category = "Medium"

        else:
            category = "Hard"

        return {

            "raw_density": round(density, 2),

            "raw_threat": round(threat, 2),

            "traffic_density": round(Dn, 3),

            "threat_level": round(Ln, 3),

            "vehicle_speed": round(Sn, 3),

            "difficulty_index": round(
                difficulty_index,
                3
            ),

            "delay_parameter": int(T),

            "category": category
        }