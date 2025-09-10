# db.py

import psycopg2
from config import DB_PARAMS

def save_image(file_path, img_hash):
    from uuid import uuid4
    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO images (id, file_path, img_hash)
        VALUES (%s, %s, %s)
    """, (str(uuid4()), file_path, img_hash))
    conn.commit()
    cur.close()
    conn.close()

def fetch_all_images():
    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()
    cur.execute("SELECT id, file_path, img_hash FROM images")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def cleanup_old_images(days_old=120):
    import os
    from datetime import datetime, timedelta
    conn = psycopg2.connect(**DB_PARAMS)
    cur = conn.cursor()
    threshold = datetime.now() - timedelta(days=days_old)
    cur.execute("SELECT id, file_path FROM images WHERE created_at < %s", (threshold,))
    records = cur.fetchall()
    for id_, path in records:
        try:
            os.remove(path)
        except FileNotFoundError:
            pass
        cur.execute("DELETE FROM images WHERE id = %s", (id_,))
    conn.commit()
    cur.close()
    conn.close()
