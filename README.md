# X2TN Perfume — React + FastAPI

Một phiên bản website động đầy đủ tính năng (React frontend + FastAPI backend + SQLite).

## Yêu cầu
- Node.js LTS (khuyến nghị v20+)
- Python 3.10+
- (Tùy chọn) Git

## Cách chạy
### 1) Backend (FastAPI)
```bash
cd backend
B1: python -m venv .venv 
B2: .venv\Scripts\activate
B3: pip install -r requirements.txt
uvicorn app.main:app --reload

BƯỚC DỰ PHÒNG: cd backend
.venv\Scripts\activate
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```
API sẽ chạy tại: http://127.0.0.1:8000 (Swagger: http://127.0.0.1:8000/docs)

**Tài khoản admin mặc định:** `admin` / `admin123` (hãy đổi ngay trong môi trường thật).

### 2) Frontend (React + Vite)
```bash
cd frontend
npm install
npm run dev
```
Mặc định chạy tại: http://127.0.0.1:5173

### 3) Kết nối Frontend ↔ Backend
Frontend sẽ gọi API tại `http://127.0.0.1:8000`. Tuỳ chỉnh bằng biến môi trường:
- Tạo file `.env` trong `frontend` với nội dung:
  ```
  VITE_API_BASE=http://127.0.0.1:8000
  ```

## Cấu trúc
```
perfume-shop/
├─ backend/
│  ├─ app/
│  │  ├─ main.py          # app FastAPI, CORS, seed data
│  │  ├─ database.py      # kết nối SQLite
│  │  ├─ models.py        # ORM models: User, Product, Order, ...
│  │  ├─ schemas.py       # Pydantic schemas
│  │  ├─ deps.py          # auth helpers (hash, JWT)
│  │  └─ routers/         # các route
│  │     ├─ auth.py
│  │     ├─ products.py
│  │     ├─ admin.py
│  │     ├─ orders.py
│  │     └─ contact.py
│  └─ requirements.txt
└─ frontend/
   ├─ index.html
   ├─ vite.config.js
   ├─ package.json
   └─ src/
      ├─ main.jsx
      ├─ App.jsx
      ├─ styles.css
      ├─ lib/api.js
      ├─ components/
      └─ pages/
```

## Ghi chú bảo mật
- **Đổi** `SECRET_KEY` trong `backend/app/deps.py` trước khi lên production.
- Không dùng token mặc định / mật khẩu mặc định trên máy chủ thật.
- Cân nhắc cấu hình HTTPS và reverse proxy (Nginx) khi deploy.

## Triển khai (gợi ý nhanh)
- **Backend**: Dùng Railway/Render/Fly.io/VM bất kỳ (chạy `uvicorn`).
- **Frontend**: Build `npm run build` rồi deploy lên Netlify/Vercel/Nginx tĩnh.
- Cập nhật biến `VITE_API_BASE` để trỏ đúng URL API.

-NEW // Cần cài đặt thư viện biểu đồ: npm install chart.js react-chartjs-2
