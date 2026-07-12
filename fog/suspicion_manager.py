from fog.suspicion_score import SuspicionScore
from fog.adaptive_weights import AdaptiveWeights
from fog.dynamic_threshold import DynamicThreshold


class SuspicionManager:
    """
    Central manager for dynamic suspicion score computation.

    Responsibilities:
    1. Maintain anomaly counters.
    2. Compute adaptive weights.
    3. Compute final suspicion score.
    4. Maintain rolling window.
    5. Compute dynamic threshold.
    6. Classify vehicles based on the dynamic threshold.
    """

    def __init__(self):

        self.score_calculator = SuspicionScore()

        self.weight_calculator = AdaptiveWeights()

        self.threshold_calculator = DynamicThreshold()

        # ------------------------------------
        # Network-wide anomaly counters
        # ------------------------------------

        self.vdf_anomalies = 0
        self.spatial_anomalies = 0
        self.temporal_anomalies = 0
        self.history_anomalies = 0

    # ----------------------------------------------------
    # Update anomaly counters
    # ----------------------------------------------------

    def update_anomaly_counts(
            self,
            vdf_score,
            spatial_score,
            temporal_score,
            history_score,
            anomaly_limit=0.50
    ):

        if vdf_score >= anomaly_limit:
            self.vdf_anomalies += 1

        if spatial_score >= anomaly_limit:
            self.spatial_anomalies += 1

        if temporal_score >= anomaly_limit:
            self.temporal_anomalies += 1

        if history_score >= anomaly_limit:
            self.history_anomalies += 1

    # ----------------------------------------------------
    # Evaluate Vehicle
    # ----------------------------------------------------

    def evaluate_vehicle(
            self,
            vehicle_id,
            vdf_score,
            spatial_score,
            temporal_score,
            history_score
    ):

        # Update anomaly statistics

        self.update_anomaly_counts(

            vdf_score,

            spatial_score,

            temporal_score,

            history_score

        )

        # Compute adaptive weights

        weights = self.weight_calculator.compute_weights(

            self.vdf_anomalies,

            self.spatial_anomalies,

            self.temporal_anomalies,

            self.history_anomalies

        )

        # Compute Final Suspicion Score

        final_score = self.score_calculator.calculate_final_score(

            vdf_score,

            spatial_score,

            temporal_score,

            history_score,

            weights["alpha"],

            weights["beta"],

            weights["gamma"],

            weights["delta"]

        )

        # Store score in rolling window

        self.threshold_calculator.add_score(

            vehicle_id,

            final_score

        )

        # Compute dynamic threshold

        threshold = self.threshold_calculator.calculate_threshold()

        # Final decision

        classification = self.classify_vehicle(

            final_score,

            threshold

        )

        return {

            "vehicle_id": vehicle_id,

            "weights": weights,

            "suspicion_score": final_score,

            "threshold": threshold,

            "classification": classification

        }

    # ----------------------------------------------------
    # Vehicle Classification
    # ----------------------------------------------------

    def classify_vehicle(
            self,
            suspicion_score,
            threshold
    ):

        if suspicion_score >= threshold:

            return "LIKELY_SYBIL"

        else:

            return "GENUINE"

    # ----------------------------------------------------
    # Display Network Statistics
    # ----------------------------------------------------

    def display_statistics(self):

        print("\nNetwork Anomaly Statistics")
        print("------------------------------")

        print("VDF       :", self.vdf_anomalies)

        print("Spatial   :", self.spatial_anomalies)

        print("Temporal  :", self.temporal_anomalies)

        print("History   :", self.history_anomalies)

        print("------------------------------")

        self.threshold_calculator.display_statistics()