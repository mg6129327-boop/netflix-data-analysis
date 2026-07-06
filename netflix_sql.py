import sqlite3

conn = sqlite3.connect('netflix.db')
cur = conn.cursor()

while True:
    query = input("SQL> ")
    if query.lower() == "exit":
        break
    try:
        cur.execute(query)
        if query.strip().lower().startswith("select") or query.strip().lower().startswith("with"):
            for row in cur.fetchall():
                print(row)
        else:
            conn.commit()
            print("Done")
    except Exception as e:
        print("Error:", e)

conn.close()