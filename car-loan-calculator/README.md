# โปรแกรมคำนวณค่างวดรถ (Flask)

## วิธีรันบนเครื่อง (Local)
1) ติดตั้ง Python 3.10+
2) ติดตั้งแพ็กเกจ
```
pip install -r requirements.txt
```
3) รันเซิร์ฟเวอร์
```
python app.py
```
4) เปิดเบราว์เซอร์ไปที่ http://127.0.0.1:5000

## โครงสร้างโฟลเดอร์
```
car-loan-calculator/
├─ app.py
├─ requirements.txt
└─ templates/
   └─ index.html
```

## Deploy เป็นเว็บ (ตัวเลือก)
### Render / Railway / ฯลฯ
- สร้างบริการแบบ Python/Flask
- ใช้คำสั่งติดตั้ง: `pip install -r requirements.txt`
- คำสั่งรัน (Start command): `gunicorn app:app`

### Heroku
1) ติดตั้ง Heroku CLI
2) สร้างไฟล์ `Procfile` ที่มีบรรทัดเดียว:
```
web: gunicorn app:app
```
3) `git init && git add . && git commit -m "init"`
4) `heroku create`
5) `git push heroku main`
