
# RSA Algorithm in Python

# Step 1: Choose two prime numbers
p = 61
q = 53

# Step 2: Calculate n
n = p * q

# Step 3: Calculate Euler's Totient
phi = (p - 1) * (q - 1)

# Step 4: Choose public key exponent (e)
e = 17

# Step 5: Calculate private key exponent (d)
d = pow(e, -1, phi)

# Display public and private keys
print("Public Key:", (e, n))
print("Private Key:", (d, n))

# Step 6: Take message from user
message = input("\nEnter a message: ")

# Step 7: Convert message into numbers
message_numbers = []

for character in message:
    message_numbers.append(ord(character))

# Step 8: Encrypt the message
encrypted_message = []

for number in message_numbers:
    encrypted_number = pow(number, e, n)
    encrypted_message.append(encrypted_number)

print("\nEncrypted Message:", encrypted_message)

# Step 9: Decrypt the message
decrypted_message = ""

for number in encrypted_message:
    decrypted_number = pow(number, d, n)
    decrypted_message += chr(decrypted_number)

print("\nDecrypted Message:", decrypted_message)
