import pymongo 
from pymongo.errors import ConnectionFailure

# KONFIGURASI (Biasanya nanti di taruh di file terpisah .env, tapi sekarang disini dulu)
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "human_capital_db"

def test_connection():
    print("⏳ Mencoba menghubungkan ke MongoDB..")

    try:
        #1. Buka Jalur Telepon (Client)
        # serverSelectionTimeoutMS=5000 artinya: Kalau 5 detik gak nyambung, nyerah aja.
        client = pymongo.MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)

        #2. Cek apakah ada nada sambung ? (Ping Server)
        client.admin.command('ping')
        print("✅ BERHASIL! Koneksi ke Docker MongoDB stabil")

        #3. Akses Database (Kalau belum ada, otomatis dibuat virtual dulu)
        db = client[DB_NAME]

        #4. Cek Collections yang ada
        print(f"📁 Database terpilih: {DB_NAME}")
        print(" List Collection saat ini: ", db.list_collection_names())
        
        return db
    
    except ConnectionFailure:
        print("❌ GAGAL: TIdak bisa connect ke MongoDB.")
        print("   Tips: Pastikan Docker sudah jalan (docker ps)")
        return None
    
# --- EKSEKUSI ---

if __name__ == "__main__":
    database = test_connection()