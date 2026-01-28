import pymongo
import random
from faker import Faker

# --- KONFIGURASI ---
MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "human_capital_db"

def generate_dummy_data():

    # 1. Koneksi Ulang (Copy logic dari database_setup)
    client = pymongo.MongoClient(MONGO_URI)
    db = client[DB_NAME]
    users_collection = db["users"] #Kita targetkan collection 'users'

    # 2. Siapkan Fkaer (Si Pembohong)
    fake = Faker('id_ID') # Setting Locale Indonesia (biar namanya Budi, bukan John)

    print("🚀 Memulai proses generate data...")

    # 3. Hapus data lama (opsional, biar bersih setiap kali run)
    users_collection.delete_many({})
    print("🧹 Data lama dibersihkan.")

    # 4. Looping bikin 50 orang
    dummy_data = []
    roles = ["Staff", "Manager", "Intern", "VP"]
    divisions = ["IT", "HR", "Finance", "Marketing"]

    for i in range(50) : 
        # Membuat Dictionary yang merupakan struktur data penting di python dan MongoDB
        user = {
            "name"          : fake.name(),
            "email"         : fake.email(),
            "phone"         : fake.phone_number(),
            "role"          : random.choice(roles),
            "division"      : random.choice(divisions),
            "joined_date"   : fake.date_between(start_date='-2y', end_date='today').isoformat(),
            "salary"        : random.randint(5, 20) * 1000000, # Gaji 5jt - 20jt
            "is_active"     : True
        }
        dummy_data.append(user)
    
    # 5. Masukkan ke MongoDB (Bulk Insert - Sekaligus banyak biar cepat)
    result = users_collection.insert_many(dummy_data)

    print(f"✅ SUKSES! {len(result.inserted_ids)} data karyawan palsu berhasil dibuat.")
    print("👉 Sekarang cek MongoDB Compass, refresh database-nya.")

if __name__ == "__main__" :
    generate_dummy_data()