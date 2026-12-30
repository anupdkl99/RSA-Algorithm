
# RSA Algorithm with User Input

# Step 1: Take two prime numbers
p = int(input("Enter first prime number (p): "))
q = int(input("Enter second prime number (q): "))

# Step 2: Calculate n
n = p * q

# Step 3: Calculate Euler's Totient
phi = (p - 1) * (q - 1)

# Step 4: Choose public key exponent
e = 17

# Step 5: Calculate private key
d = pow(e, -1, phi)

# Display keys
print("\nPublic Key:", (e, n))
print("Private Key:", (d, n))

# Step 6: Take message input
message = input("\nEnter your message: ")

# Step 7: Encrypt message
encrypted_message = []

for character in message:
    number = ord(character)
    encrypted_number = pow(number, e, n)
    encrypted_message.append(encrypted_number)

print("\nEncrypted Message:", encrypted_message)

# Step 8: Decrypt message
decrypted_message = ""

for number in encrypted_message:
    decrypted_number = pow(number, d, n)
    decrypted_message += chr(decrypted_number)

print("\nDecrypted Message:", decrypted_message)
