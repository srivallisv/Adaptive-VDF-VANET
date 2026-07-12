import statistics
import time


class DynamicThreshold:
    """
    Dynamic Threshold Computation

    Uses

        • Hybrid Rolling Window
        • Median
        • Median Absolute Deviation (MAD)
        • Threshold Clipping
    """

    def __init__(
        self,
        max_window_size=50,
        time_window=30,
        k=1.5,
        tau_min=0.35,
        tau_max=0.75
):

        self.max_window_size = max_window_size

        self.time_window = time_window

        self.k = k

        self.tau_min = tau_min

        self.tau_max = tau_max

        self.window = []

    # --------------------------------------------------
    # Add New Suspicion Score
    # --------------------------------------------------

    def add_score(
            self,
            vehicle_id,
            score
    ):

        current_time = time.time()

        self.window.append({

            "vehicle_id": vehicle_id,

            "timestamp": current_time,

            "score": score

        })

        self.remove_old_entries()

    # --------------------------------------------------
    # Remove Expired Entries
    # --------------------------------------------------

    def remove_old_entries(self):

        current_time = time.time()

        # -------------------------------
        # Time-based window
        # -------------------------------

        self.window = [

            record

            for record in self.window

            if current_time - record["timestamp"]
            <= self.time_window

        ]

        # -------------------------------
        # Vehicle-count window
        # -------------------------------

        if len(self.window) > self.max_window_size:

            self.window = self.window[-self.max_window_size:]

    # --------------------------------------------------
    # Median
    # --------------------------------------------------

    def calculate_median(self):

        if len(self.window) == 0:

            return 0

        scores = [

            record["score"]

            for record in self.window

        ]

        return statistics.median(scores)

    # --------------------------------------------------
    # MAD
    # --------------------------------------------------

    def calculate_mad(self):

        if len(self.window) == 0:

            return 0

        median = self.calculate_median()

        deviations = [

            abs(record["score"] - median)

            for record in self.window

        ]

        return statistics.median(deviations)

    # --------------------------------------------------
    # Dynamic Threshold
    # --------------------------------------------------

    def calculate_threshold(self):

        if len(self.window) == 0:

            return self.tau_min

        median = self.calculate_median()

        mad = self.calculate_mad()

        threshold = median + self.k * mad

        threshold = max(

            self.tau_min,

            threshold

        )

        threshold = min(

            self.tau_max,

            threshold

        )

        return round(threshold, 3)

    # --------------------------------------------------
    # Display Statistics
    # --------------------------------------------------

    def display_statistics(self):

        print("\nDynamic Threshold Statistics")
        print("--------------------------------")

        print("Window Size :", len(self.window))

        print("Median      :", round(
            self.calculate_median(), 3
        ))

        print("MAD         :", round(
            self.calculate_mad(), 3
        ))

        print("Threshold   :", self.calculate_threshold())

        print("--------------------------------")