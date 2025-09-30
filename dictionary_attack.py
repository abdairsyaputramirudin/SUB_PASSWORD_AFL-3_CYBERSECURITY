import hashlib

# Target hash
target = "0110b96270248f746ecca06f1ce09746"

# Fungsi untuk menghitung MD5
def md5_hex(b):
    return hashlib.md5(b.encode()).hexdigest()

# Membaca pinlist.txt
with open('pinlist.txt', 'r') as file:
    for pin in file:
        pin = pin.strip()  # Menghapus spasi dan newline
        if md5_hex(pin) == target:
            print(f"PIN ditemukan: {pin}")
            break
