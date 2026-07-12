import math


class AdaptiveWeights:
    """
    Adaptive Weight Computation using Softmax Normalization.

    Computes dynamic weights for:

        α -> VDF Score
        β -> Spatial Score
        γ -> Temporal Score
        δ -> History Score

    The weights always satisfy:

        α + β + γ + δ = 1

    The component showing more anomalies
    automatically receives a higher weight.
    """

    def __init__(self):
        pass

    # --------------------------------------------------
    # Compute Softmax Weights
    # --------------------------------------------------

    def compute_weights(
        self,
        vdf_anomalies,
        spatial_anomalies,
        temporal_anomalies,
        history_anomalies
    ):

        counts = [
            max(0, vdf_anomalies),
            max(0, spatial_anomalies),
            max(0, temporal_anomalies),
            max(0, history_anomalies)
        ]

        total = sum(counts)

        # ------------------------------------------
        # No anomalies observed
        # ------------------------------------------

        if total == 0:

            return {
                "alpha": 0.25,
                "beta": 0.25,
                "gamma": 0.25,
                "delta": 0.25
            }

        # ------------------------------------------
        # Normalize anomaly counts
        # ------------------------------------------

        normalized = [

            count / total

            for count in counts

        ]

        # ------------------------------------------
        # Softmax
        # ------------------------------------------

        exp_values = [

            math.exp(value)

            for value in normalized

        ]

        denominator = sum(exp_values)

        weights = [

            value / denominator

            for value in exp_values

        ]

        return {

            "alpha": round(weights[0], 3),

            "beta": round(weights[1], 3),

            "gamma": round(weights[2], 3),

            "delta": round(weights[3], 3)

        }

    # --------------------------------------------------
    # Print Weights
    # --------------------------------------------------

    def display_weights(
        self,
        weights
    ):

        print("\nAdaptive Weights")
        print("--------------------------")

        print("Alpha (VDF)      :", weights["alpha"])
        print("Beta (Spatial)   :", weights["beta"])
        print("Gamma (Temporal) :", weights["gamma"])
        print("Delta (History)  :", weights["delta"])

        print("--------------------------")

        total = (
            weights["alpha"]
            + weights["beta"]
            + weights["gamma"]
            + weights["delta"]
        )

        print("Total            :", round(total, 3))