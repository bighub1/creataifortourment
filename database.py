# database.py
import mysql.connector
from config import DB_CONFIG, DAY_MAP, PERIOD_TIMES

def execute_query(query, params=None):
    """ฟังก์ชันกลางสำหรับรัน SQL และคืนค่าเป็น JSON Object (Dict)"""
    try:
        cnx = mysql.connector.connect(**DB_CONFIG)
        cursor = cnx.cursor(dictionary=True) 
        cursor.execute(query, params)
        result = cursor.fetchall()
        cnx.commit()
        cursor.close(); cnx.close()
        return result
    except Exception as e:
        print(f"❌ DB Error: {e}")
        return []

def get_readable_time(slot_code):
    """แปลงรหัสเวลา (เช่น จ.1) เป็นข้อความ (เช่น วันจันทร์ 08:00-09:00)"""
    try:
        day_key, period_str = slot_code.split('.')
        period = int(period_str)
        day_full = DAY_MAP.get(day_key, day_key)
        time_range = PERIOD_TIMES.get(period, "เวลาไม่ระบุ")
        return f"{day_full} ({time_range})"
    except:
        return slot_code

def save_schedule_to_db(schedule):
    """บันทึกตารางสอนลง DB"""
    cnx = mysql.connector.connect(**DB_CONFIG)
    cur = cnx.cursor()
    
    # ล้างข้อมูลเก่า
    cur.execute("TRUNCATE TABLE final_schedule") 
    
    # เตรียมข้อมูลใหม่
    sql = """INSERT INTO final_schedule 
             (group_department, group_year, group_number, subject_id, class_type, teacher_name, classroom_name, time_slot, subject_name) 
             VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
    
    data = []
    for gene in schedule:
        readable_time = get_readable_time(gene[5]) 
        data.append((
            gene[0][0], gene[0][1], gene[0][2], # Group Info
            gene[1], # Subject ID
            gene[2], # Type
            gene[3], # Teacher
            gene[4], # Room
            readable_time, # Time Text
            gene[6]  # Subject Name
        ))
    
    cur.executemany(sql, data)
    cnx.commit(); cur.close(); cnx.close()