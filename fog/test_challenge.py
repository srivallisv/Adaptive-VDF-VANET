from fog.challenge import ChallengeGenerator

generator = ChallengeGenerator("FOG_001")

challenge = generator.generate_challenge(
    "PSN_A73D91LK"
)

print("=" * 60)

for key, value in challenge.items():
    print(f"{key:12}: {value}")