from fog.adaptive_weights import AdaptiveWeights

weights = AdaptiveWeights()

print("==============================")
print("ADAPTIVE WEIGHTS TEST")
print("==============================")

result = weights.compute_weights(

    vdf_anomalies=50,

    spatial_anomalies=20,

    temporal_anomalies=20,

    history_anomalies=10

)

weights.display_weights(result)