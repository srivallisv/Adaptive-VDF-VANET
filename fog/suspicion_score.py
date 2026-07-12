import math


class SuspicionScore:
    """
    Dynamic Suspicion Score Computation

    Computes:
    1. VDF Score
    2. History Score

    (Spatial Score and Temporal Score will be added later.)
    """

    def __init__(
            self,
            decay_factor=0.3
    ):

        # Small value to avoid division by zero
        self.epsilon = 0.001

        # Lambda used in exponential history model
        self.decay_factor = decay_factor

    # ==================================================
    # VDF SCORE
    # ==================================================

    def calculate_vdf_score(
            self,
            actual_time,
            expected_time
    ):
        """
        Calculates the VDF Suspicion Score.

        Formula:

        VDF Score =
        min(1, |Ta - Te| / (Te + epsilon))

        where

        Ta = Actual VDF solve time
        Te = Expected VDF solve time
        """

        score = abs(
            actual_time - expected_time
        ) / (
            expected_time + self.epsilon
        )

        score = min(1, score)

        return round(score, 3)

    # ==================================================
    # HISTORY SCORE
    # ==================================================

    def calculate_history_score(
            self,
            suspicious_events
    ):
        """
        Calculates History Score.

        Formula:

        History Score =
        1 - exp(-lambda × N)

        where

        N = Previous suspicious events
        lambda = Decay factor
        """

        score = 1 - math.exp(

            -self.decay_factor *

            suspicious_events

        )

        score = min(1, score)

        return round(score, 3)

    # ==================================================
    # TEMPORAL SCORE
    # ==================================================

    def calculate_temporal_score(
            self,
            beacon_intervals,
            cv_max=0.25
    ):
        """
        Calculates Temporal Score.

        Workflow

        Beacon Intervals
              ↓
            Mean
              ↓
      Standard Deviation
              ↓
     Coefficient of Variation
              ↓
        Temporal Score
        """

        if len(beacon_intervals) < 2:
            return 0

        # Mean

        mean_interval = (

            sum(beacon_intervals)

            /

            len(beacon_intervals)

        )

        # Standard deviation

        variance = sum(

            (interval - mean_interval) ** 2

            for interval in beacon_intervals

        ) / len(beacon_intervals)

        std_dev = math.sqrt(variance)

        # Coefficient of Variation

        cv = std_dev / (

            mean_interval +

            self.epsilon

        )

        # Normalize

        score = min(

            1,

            cv / cv_max

        )

        return {

            "mean_interval":
            round(mean_interval, 3),

            "standard_deviation":
            round(std_dev, 3),

            "cv":
            round(cv, 3),

            "temporal_score":
            round(score, 3)

        }

    # ==================================================
    # SPATIAL SCORE
    # ==================================================

    def calculate_spatial_score(
            self,
            previous_position,
            current_position,
            previous_speed,
            current_speed,
            previous_time,
            current_time,
            gps_tolerance=2.0
    ):
        """
        Calculates Spatial Score.

        Formula:

        Spatial Score =
        min(
            1,
            Observed Distance /
            Maximum Feasible Distance
        )
        """

        x1, y1 = previous_position
        x2, y2 = current_position

        observed_distance = math.sqrt(

            (x2 - x1) ** 2 +

            (y2 - y1) ** 2

        )

        delta_time = current_time - previous_time

        if delta_time <= 0:

            return {

                "observed_distance": 0,

                "maximum_distance": 0,

                "average_speed": 0,

                "spatial_score": 1

            }

        average_speed = (

            previous_speed +

            current_speed

        ) / 2

        maximum_distance = (

            average_speed *

            delta_time

        ) + gps_tolerance

        score = min(

            1,

            observed_distance /

            maximum_distance

        )

        return {

            "observed_distance":
            round(observed_distance, 3),

            "maximum_distance":
            round(maximum_distance, 3),

            "average_speed":
            round(average_speed, 3),

            "spatial_score":
            round(score, 3)

        }

    # ==================================================
    # FINAL SUSPICION SCORE
    # ==================================================

    def calculate_final_score(
            self,
            vdf_score,
            spatial_score,
            temporal_score,
            history_score,
            alpha=0.35,
            beta=0.30,
            gamma=0.20,
            delta=0.15
    ):
        """
        Calculates the overall Dynamic Suspicion Score.

        SS = αVDF + βSpatial + γTemporal + δHistory
        """

        final_score = (

            alpha * vdf_score +

            beta * spatial_score +

            gamma * temporal_score +

            delta * history_score

        )

        final_score = min(1, final_score)

        return round(final_score, 3)