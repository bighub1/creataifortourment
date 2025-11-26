# config.py

# 1. ตั้งค่า Database (ใช้ค่าเดิมของคุณ)
DB_CONFIG = {
    'host': '119.59.103.48',      
    'user': 'phpmyadmin',         
    'password': 'Mm-0801161691',  
    'database': 'class_schedule', 
    'connect_timeout': 10
}

# 2. ตั้งค่า Session (✅ เพิ่มส่วนนี้)
# คีย์นี้ใช้เข้ารหัส Cookie ต้องเก็บเป็นความลับ
SECRET_KEY = "my_super_secret_key_1234" 

# 3. ตั้งค่าอื่นๆ (เหมือนเดิม)
POPULATION_SIZE = 200
MAX_GENERATIONS = 500
MUTATION_RATE = 0.1
PERIOD_TIMES = {1: "08:00-09:00", 2: "09:00-10:00", 3: "10:00-11:00", 4: "11:00-12:00", 5: "13:00-14:00", 6: "14:00-15:00", 7: "15:00-16:00", 8: "16:00-17:00"}
DAY_MAP = {'จ': 'วันจันทร์', 'อ': 'วันอังคาร', 'พ': 'วันพุธ', 'พฤ': 'วันพฤหัสบดี', 'ศ': 'วันศุกร์'}
TIME_SLOTS = [f'{d}.{i}' for d in ['จ', 'อ', 'พ', 'พฤ', 'ศ'] for i in range(1, 6)]