import hashlib

# Target hash
target = "b20f8b0405b88e2b0b50eb3356d34ba7"

# Fungsi untuk menghitung MD5
def md5_hex(b):
    return hashlib.md5(b).hexdigest()

# KDF 3x
def kdf_three(salt, pin):
    h = (salt + pin).encode()  
    h1 = md5_hex(h)          
    h2 = md5_hex(h1.encode())  
    h3 = md5_hex(h2.encode())  
    return h3

# Brute force mencari PIN dengan salt dan KDF 3x
for salt in "0123456789":  # Mencoba semua kemungkinan salt
    for i in range(1000000):
        pin = f"{i:06d}"
        if kdf_three(salt, pin) == target:
            print(f"Salt ditemukan: {salt}, PIN ditemukan: {pin}")
            break
