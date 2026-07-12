from fog.dynamic_threshold import DynamicThreshold

threshold = DynamicThreshold()

print("==============================")
print("DYNAMIC THRESHOLD TEST")
print("==============================")

scores = [

    0.15,
    0.18,
    0.22,
    0.25,
    0.27,
    0.30,
    0.85

]

for i, score in enumerate(scores):

    threshold.add_score(

        f"V{i+1}",

        score

    )

threshold.display_statistics()