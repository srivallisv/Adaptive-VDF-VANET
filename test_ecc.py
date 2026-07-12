from authentication.ecc import ECC

# Generate keys
private_key, public_key = ECC.generate_key_pair()

print("ECC Key Pair Generated\n")

# Serialize public key
pem_key = ECC.serialize_public_key(public_key)

print("Serialized Public Key:\n")
print(pem_key)

# Deserialize
loaded_public_key = ECC.deserialize_public_key(pem_key)

print("\nPublic Key Successfully Loaded\n")

# Sign data
message = "Hello VANET"

signature = ECC.sign_data(private_key, message)

print("Message Signed")

# Verify
result = ECC.verify_signature(
    loaded_public_key,
    message,
    signature
)

print("Signature Valid:", result)