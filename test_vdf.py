from fog.vdf import AdaptiveVDF

vdf = AdaptiveVDF()

challenge = 12345678901234567890

delay = 1500

print("=" * 60)
print("Vehicle Solving VDF")
print("=" * 60)

result = vdf.evaluate(
    challenge,
    delay
)

for k, v in result.items():
    print(f"{k:20}: {v}")

print()

print("=" * 60)
print("Fog Verification")
print("=" * 60)

status = vdf.verify(
    challenge,
    delay,
    result["vdf_output"]
)

print("Verification :", status)