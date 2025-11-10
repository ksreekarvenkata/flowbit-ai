import json, os, time, psycopg

DB_URL = os.getenv("DATABASE_URL", "postgres://sreekar:mysecret@db:5432/analytics")
DATA_PATH = "/app/data/Analytics_Test_Data.json"

def wait_for_db(retries=20, delay=3):
    for i in range(retries):
        try:
            with psycopg.connect(DB_URL) as conn:
                print("✅ Database is ready.")
                return True
        except Exception as e:
            print(f"Waiting for db... ({i+1}/{retries}) {e}")
            time.sleep(delay)
    print("❌ Could not connect to DB after retries.")
    return False

def main():
    print("Import script started, reading:", DATA_PATH)
    if not wait_for_db():
        print("DB not available, exiting.")
        return

    # ✅ Load data
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    invoices = data if isinstance(data, list) else data.get("invoices", [])
    print(f"Found {len(invoices)} invoices in JSON")

    with psycopg.connect(DB_URL) as conn:
        cur = conn.cursor()
        cur.execute("""
            DROP TABLE IF EXISTS invoices;
            CREATE TABLE invoices (
                invoice_id TEXT PRIMARY KEY,
                vendor_id TEXT,
                date DATE,
                amount NUMERIC,
                status TEXT,
                category TEXT
            );
        """)

        inserted, skipped = 0, 0
        for inv in invoices:
            if not isinstance(inv, dict):
                skipped += 1
                continue

            inv_id = inv.get("id") or inv.get("invoice_id") or inv.get("invoiceNumber")
            if not inv_id:  # ❌ Skip rows without ID
                skipped += 1
                continue

            vendor = inv.get("vendor", {}) or {}
            cur.execute("""
                INSERT INTO invoices (invoice_id, vendor_id, date, amount, status, category)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON CONFLICT (invoice_id) DO NOTHING;
            """, (
                inv_id,
                vendor.get("id"),
                inv.get("date"),
                inv.get("amount"),
                inv.get("status"),
                inv.get("category"),
            ))
            inserted += 1

        conn.commit()
    print(f"✅ Import finished successfully. Inserted {inserted}, skipped {skipped} due to missing ID.")

if __name__ == "__main__":
    main()

