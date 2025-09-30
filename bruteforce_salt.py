import hashlib

# Target hash
target = "8d4c531eb4b0f54df72aa6839abbeaec"

# Fungsi untuk menghitung MD5
def md5_hex(b):
    return hashlib.md5(b.encode()).hexdigest()

# Brute force mencari PIN dengan salt
for salt in "0123456789":  # Mencoba semua kemungkinan salt
    for i in range(1000000):
        pin = f"{i:06d}"
        if md5_hex(salt + pin) == target:
            print(f"Salt ditemukan: {salt}, PIN ditemukan: {pin}")
            break
