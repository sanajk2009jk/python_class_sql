import sqlite3

class Clinic:
    def __init__(self, db='clinic.db'):
        self.conn = sqlite3.connect(db)
        self.cursor = self.conn.cursor()
        self.create_tables()

    def create_tables(self):
        self.cursor.execute('CREATE TABLE IF NOT EXISTS patient (pcode INTEGER PRIMARY KEY AUTOINCREMENT, pname TEXT, pfamily TEXT, phone TEXT)')
        self.cursor.execute('CREATE TABLE IF NOT EXISTS doctor (dcode INTEGER PRIMARY KEY AUTOINCREMENT, dname TEXT, dfamily TEXT, specialty TEXT)')
        self.cursor.execute('CREATE TABLE IF NOT EXISTS appointment (acode INTEGER PRIMARY KEY AUTOINCREMENT, pcode INTEGER, dcode INTEGER, adate TEXT)')
        self.cursor.execute('CREATE TABLE IF NOT EXISTS invoice (icode INTEGER PRIMARY KEY AUTOINCREMENT, acode INTEGER, total REAL, issue_date TEXT)')
        self.conn.commit()

    # --- PATIENT METHODS ---
    def insert_patient(self, name, family, phone):
        self.cursor.execute("INSERT INTO patient (pname, pfamily, phone) VALUES (?,?,?)", (name, family, phone))
        self.conn.commit()

    def delete_patient(self, pcode):
        self.cursor.execute("DELETE FROM patient WHERE pcode=?", (pcode,))
        self.conn.commit()

    def update_patient(self, pcode, name, family, phone):
        self.cursor.execute("UPDATE patient SET pname=?, pfamily=?, phone=? WHERE pcode=?", (name, family, phone, pcode))
        self.conn.commit()

    def search_patient(self, name):
        self.cursor.execute("SELECT * FROM patient WHERE pname LIKE ?", ('%' + name + '%',))
        return self.cursor.fetchall()

    def show_patient(self):
        self.cursor.execute("SELECT * FROM patient")
        return self.cursor.fetchall()

    # --- DOCTOR METHODS ---
    def insert_doctor(self, name, family, spec):
        self.cursor.execute("INSERT INTO doctor (dname, dfamily, specialty) VALUES (?,?,?)", (name, family, spec))
        self.conn.commit()

    def delete_doctor(self, dcode):
        self.cursor.execute("DELETE FROM doctor WHERE dcode=?", (dcode,))
        self.conn.commit()

    def update_doctor(self, dcode, name, family, spec):
        self.cursor.execute("UPDATE doctor SET dname=?, dfamily=?, specialty=? WHERE dcode=?", (name, family, spec, dcode))
        self.conn.commit()

    def search_doctor(self, name):
        self.cursor.execute("SELECT * FROM doctor WHERE dname LIKE ?", ('%' + name + '%',))
        return self.cursor.fetchall()

    def show_doctor(self):
        self.cursor.execute("SELECT * FROM doctor")
        return self.cursor.fetchall()

    # --- APPOINTMENT METHODS ---
    def insert_appointment(self, pcode, dcode, adate):
        self.cursor.execute("INSERT INTO appointment (pcode, dcode, adate) VALUES (?,?,?)", (pcode, dcode, adate))
        self.conn.commit()

    def delete_appointment(self, acode):
        self.cursor.execute("DELETE FROM appointment WHERE acode=?", (acode,))
        self.conn.commit()

    def update_appointment(self, acode, pcode, dcode, adate):
        self.cursor.execute("UPDATE appointment SET pcode=?, dcode=?, adate=? WHERE acode=?", (pcode, dcode, adate, acode))
        self.conn.commit()

    def search_appointment(self, acode):
        self.cursor.execute("SELECT * FROM appointment WHERE acode=?", (acode,))
        return self.cursor.fetchall()

    def show_appointment(self):
        self.cursor.execute("SELECT * FROM appointment")
        return self.cursor.fetchall()

    # --- INVOICE METHODS ---
    def insert_invoice(self, acode, total, date):
        self.cursor.execute("INSERT INTO invoice (acode, total, issue_date) VALUES (?,?,?)", (acode, total, date))
        self.conn.commit()

    def delete_invoice(self, icode):
        self.cursor.execute("DELETE FROM invoice WHERE icode=?", (icode,))
        self.conn.commit()

    def update_invoice(self, icode, acode, total, date):
        self.cursor.execute("UPDATE invoice SET acode=?, total=?, issue_date=? WHERE icode=?", (acode, total, date, icode))
        self.conn.commit()

    def search_invoice(self, icode):
        self.cursor.execute("SELECT * FROM invoice WHERE icode=?", (icode,))
        return self.cursor.fetchall()

    def show_invoice(self):
        self.cursor.execute("SELECT * FROM invoice")
        return self.cursor.fetchall()
