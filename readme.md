สิ่งสำคัญที่สุดคือการระบุ API URL ให้ตรงกับเครื่อง Backend

เปิดไฟล์ JavaScript หลักของโปรเจกต์ (เช่น script.js, config.js, หรือในแท็ก <script> ของ index.html)

ค้นหาตัวแปรที่ชื่อ BASE_URL หรือ API_URL

แก้ไขให้เป็น IP ของเครื่อง Backend:

JavaScript

// ❌ ถ้า Frontend กับ Backend อยู่เครื่องเดียวกัน
const BASE_URL = 'http://127.0.0.1:5000';

// ✅ ถ้า Frontend อยู่คนละเครื่องกับ Backend (เช่นเปิดผ่านมือถือ หรือคนละคอม)
// ให้ใส่ IP ของเครื่องที่รัน Python (เช็คด้วย ipconfig)
const BASE_URL = 'http://192.168.1.50:5000'; 
🚀 วิธีการรัน (How to Run)
วิธีที่ 1: เปิดไฟล์ธรรมดา (Simple)
ดับเบิ้ลคลิกไฟล์ index.html เพื่อเปิดใน Browser ได้เลย

วิธีที่ 2: ใช้ Live Server (แนะนำสำหรับ VS Code)
หากเปิดไฟล์ธรรมดาแล้วเจอ Error เรื่อง CORS หรือรูปไม่ขึ้น

ให้ลง Extension "Live Server" ใน VS Code

คลิกขวาที่ index.html -> เลือก "Open with Live Server"

🖥️ หน้าจอที่ต้องพัฒนา (Features & Pages)
Frontend ต้องสร้างหน้าจอเพื่อรองรับ API ดังนี้:

1. 📊 หน้า Dashboard (แสดงภาพรวม)
ดึงข้อมูลมาแสดงจำนวนสถิติต่างๆ

API: GET /api/1/student-count (จำนวนกลุ่มเรียน)

API: GET /api/2/teacher-count (จำนวนอาจารย์)

API: GET /api/3/subject-count (จำนวนวิชา)

API: GET /api/4/room-count (จำนวนห้อง)

2. 🔍 หน้าค้นหาข้อมูล (Search)
สร้างฟอร์มค้นหาแยกตามประเภท

ค้นหานักเรียน: GET /api/search/student?stdname=...

ค้นหาอาจารย์: GET /api/search/teacher?teacher_name=...

ค้นหาห้อง: GET /api/search/classroom?building=...

ค้นหาวิชา: GET /api/search/subject?subject_name=...

3. 📝 หน้าเพิ่มข้อมูล (Forms - POST)
สร้างฟอร์มกรอกข้อมูลและปุ่มบันทึก

เพิ่มนักเรียน: POST /api/add-student

เพิ่มอาจารย์: POST /api/add-teacher

เพิ่มรายวิชา: POST /api/add-subject

เพิ่มห้องเรียน: POST /api/add-classroom

4. 📅 หน้าจัดตารางสอน (Scheduler)
ปุ่ม "เริ่มจัดตาราง": เรียก GET /generate_schedule (รอจนกว่าจะเสร็จ)

แสดงตารางรวม: GET /api/5/full-schedule

แสดงตารางครู: GET /api/6/teacher-schedule/<ชื่อ>

แสดงตารางนักเรียน: GET /api/7/student-schedule?dept=...

⚠️ ปัญหาที่พบบ่อย (Troubleshooting)
Q: กดปุ่มแล้วเงียบ ข้อมูลไม่มา?

A: กด F12 ดูที่ Console ว่ามี Error สีแดงไหม

A: เช็คว่า BASE_URL ถูกต้องไหม (อย่าลืม /api ถ้าในโค้ดไม่ได้ต่อท้ายไว้)

A: เช็คว่าเครื่อง Backend รัน python app.py อยู่หรือเปล่า

Q: เจอ Error "CORS Policy"?

A: ให้คนทำ Backend ไปติดตั้ง pip install flask-cors และเพิ่มโค้ด CORS(app) ในไฟล์ app.py

Q: เชื่อมต่อ Database ไม่ได้?

A: เป็นเรื่องของฝั่ง Backend ให้เช็ค DB_CONFIG ในไฟล์ Python ว่า IP และ Password ถูกต้องหรือไม่