# NeoGallery Quick Start Guide

This guide shows how to run all services needed for NeoGallery.

---

## 1. MongoDB
Make sure MongoDB is running on port 27017.

---

## 2. Backend Server (Node.js)

Open a terminal:
```powershell
cd "C:\Users\ADARSH S\Desktop\project\neo1\backend"
npm run dev
```

Backend will run on: http://localhost:5000

---

## 3. AI Service (Python)

Open a **new** terminal:
```powershell
cd "C:\Users\ADARSH S\Desktop\project\neo1\backend\ai_service"
py -3.11 -m uvicorn server:app --reload --port 8000
```

AI service will run on: http://localhost:8000

**Note:** Use Python 3.11 for GPU support. Run `py -0` to check available Python versions.

---

## 4. Frontend (React)

Open a **new** terminal:
```powershell
cd "C:\Users\ADARSH S\Desktop\project\neo1\frontend"
npm run dev
```

Frontend will run on: http://localhost:3000

---

## Service Summary

| Service | Port | Command Location |
|---------|------|------------------|
| MongoDB | 27017 | System service |
| Backend | 5000 | `neo1\backend` |
| AI Service | 8000 | `neo1\backend\ai_service` |
| Frontend | 3000 | `neo1\frontend` |

---

## Access the App

Open your browser and go to: http://localhost:3000

Navigate to **AI Studio** to generate artwork with Stable Diffusion.

---

## Troubleshooting

**AI Studio not working?**
- Check if AI service is running on port 8000
- Run: `netstat -ano | findstr :8000`

**Backend can't reach AI service?**
- Make sure AI service is running
- Check the AI service terminal for errors

**Want to use GPU for AI?**
- Verify CUDA: `py -3.11 -c "import torch; print('CUDA:', torch.cuda.is_available())"`
- Should show: `CUDA: True`
