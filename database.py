import sqlite3
import csv

def create_DB():
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    try:
        cur.execute("DROP TABLE IF EXISTS cafe")
        cur.execute("""
            CREATE TABLE cafe (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            place_id TEXT UNIQUE,
            name TEXT NOT NULL, 
            address TEXT, 
            website TEXT
            )
            """)
        print("DATABASE CREATED")

    except Exception as e:
        print(f"Exception Error: {e}")

    # cur.execute("SELECT * from cafe")
    # print(cur.description)
    con.commit()
    con.close()

def populate_DB(data):
    if not data:
        print("No Data to insert")
        return
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    try: 
        for place in data:
            place_id = place.get('id')
            name = place.get('displayName')['text']
            website = place.get('websiteUri')
            address = place.get('shortFormattedAddress')
            cur.execute("""
            INSERT INTO cafe (place_id, name, address, website)
            VALUES (?, ?, ? ,?)
            """, (place_id, name, address, website))
        con.commit()
        print(f"Successfully inserted {len(data)} record(s)")
    except sqlite3.IntegrityError:
        # Handle duplicate place_id (UNIQUE constraint)
        print("Error: Duplicate place_id found")
        con.rollback()
    except Exception as e:
        print(f"Error: {e}")
        con.rollback()
    finally:
        con.close()

def export_csv():
    """
    Export all data from the cafe table to a CSV file.
    Excel-compatible format with UTF-8 BOM encoding.
    Uses tab-separated values for better Excel compatibility.
    """
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM cafe")
    rows = cur.fetchall()
    
    column_names = [description[0] for description in cur.description]
    
    # Use UTF-8 with BOM for Excel compatibility
    # Use tab delimiter which Excel handles more reliably across different regional settings
    with open("database.csv", "w", newline="", encoding="utf-8-sig") as csv_file:
        csv_writer = csv.writer(csv_file, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        csv_writer.writerow(column_names)
        csv_writer.writerows(rows)
    
    conn.close()
    print(f"Successfully exported {len(rows)} record(s) to database.csv")
