import hashlib

# Target hash
target = "0110b96270248f746ecca06f1ce09746"

# Fungsi untuk menghitung MD5
def md5_hex(b):
    return hashlib.md5(b.encode()).hexdigest()

# Brute force mencari PIN
for i in range(1000000):  # Coba setiap PIN dari 000000 hingga 999999
    pin = f"{i:06d}"  # Membuat PIN 6 digit dengan zero-padding
    if md5_hex(pin) == target:
        print(f"PIN ditemukan: {pin}")
        break
