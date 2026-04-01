from config.db_config import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("""
    INSERT INTO fhir_patient (id, full_name, birth_date, gender, address, telecom, marital_status, insurance_number, nationality)
    SELECT
        md5(COALESCE(first_name, '') || COALESCE(last_name, '') || COALESCE(birth_date::text, '') || COALESCE(insurance_number, '')),
        first_name || ' ' || last_name,
        birth_date,
        gender,
        address || ', ' || city || ', ' || state || ' ' || zip_code,
        jsonb_build_object('phone', phone_number, 'email', email),
        marital_status,
        insurance_number,
        nationality
    FROM raw_patient
    ON CONFLICT (id) DO NOTHING
""")

conn.commit()
print("Transformed", cur.rowcount, "rows into fhir_patient")
cur.close()
conn.close()