# NeoGallery - Complete Setup Guide

## 📦 Installation & Setup Instructions

This guide will walk you through setting up the NeoGallery project from scratch.

---

## Step 1: Prerequisites

Ensure you have the following installed:

1. **Node.js** (v16 or higher)
   - Download from: https://nodejs.org/
   - Verify: `node --version`

2. **MongoDB**
   - Download from: https://www.mongodb.com/try/download/community
   - Or use MongoDB Atlas (cloud): https://www.mongodb.com/cloud/atlas

3. **Git** (optional, for version control)
   - Download from: https://git-scm.com/

---

## Step 2: Project Setup

### 2.1 Extract/Clone Project
- Extract all files to: `C:\Users\ADARSH S\Desktop\project\`
- Or navigate to your desired directory

### 2.2 Verify File Structure
Ensure you have:
- `backend/` folder with all files
- `frontend/` folder with all files

---

## Step 3: Backend Setup

### 3.1 Navigate to Backend
```bash
cd "C:\Users\ADARSH S\Desktop\project\backend"
```

### 3.2 Install Dependencies
```bash
npm install
```

This will install:
- express
- mongoose
- bcryptjs
- jsonwebtoken
- dotenv
- cors
- express-validator
- nodemon (dev)

### 3.3 Configure Environment Variables

1. Copy `.env.example` to `.env`:
```bash
copy .env.example .env
```

2. Open `.env` and configure:
```env
PORT=5000
MONGODB_URI=mongodb://localhost:27017/neogallery
JWT_SECRET=your_super_secret_jwt_key_change_this_in_production
JWT_EXPIRE=7d
NODE_ENV=development
AI_API_KEY=your_ai_api_key_here
AI_API_URL=https://api.openai.com/v1/images/generations
```

**Important**: 
- Change `JWT_SECRET` to a random string
- Update `MONGODB_URI` if using MongoDB Atlas

### 3.4 Start MongoDB

**Local MongoDB:**
```bash
# Windows (if installed as service)
net start MongoDB

# Or run mongod.exe from installation directory
```

**MongoDB Atlas:**
- Use connection string from Atlas dashboard
- Update `MONGODB_URI` in `.env`

### 3.5 Seed Database (Optional)
```bash
npm run seed
```

This creates sample users and artworks for testing.

### 3.6 Start Backend Server
```bash
npm run dev
```

You should see:
```
MongoDB Connected
Server running on port 5000
```

---

## Step 4: Frontend Setup

### 4.1 Navigate to Frontend
Open a **new terminal** and:
```bash
cd "C:\Users\ADARSH S\Desktop\project\frontend"
```

### 4.2 Install Dependencies
```bash
npm install
```

This will install:
- react
- react-dom
- react-router-dom
- axios
- react-icons
- vite (dev)
- tailwindcss (dev)
- postcss (dev)

### 4.3 Start Frontend Server
```bash
npm run dev
```

You should see:
```
VITE v4.x.x  ready in xxx ms

➜  Local:   http://localhost:3000/
➜  Network: use --host to expose
```

---

## Step 5: Access Application

1. Open browser: `http://localhost:3000`
2. You should see the NeoGallery homepage

---

## Step 6: Testing the Application

### 6.1 Create Account
- Click "Sign Up"
- Choose role: Viewer or Artist
- Fill in details and register

### 6.2 Or Use Seed Accounts
If you ran the seed script:
- **Admin**: `admin@neogallery.com` / `admin123`
- **Artist**: `artist1@neogallery.com` / `artist123`
- **Viewer**: `viewer1@neogallery.com` / `viewer123`

### 6.3 Test Features
- Browse gallery
- View artwork details
- Like and comment (if logged in)
- Generate AI art (AI Studio)
- Upload artwork (Artist role)
- Admin dashboard (Admin role)

---

## Step 7: AI Service Setup (For AI Studio Feature)

The AI Studio feature uses a Python FastAPI service with Stable Diffusion XL for image generation.

### 7.1 Hardware Requirements
- **GPU (Recommended)**: NVIDIA GPU with at least 8GB VRAM
- **CPU Fallback**: Available but slower

### 7.2 Install Python Dependencies

**Important:** Python 3.11 is recommended for best CUDA/GPU support.

1. Verify Python 3.11 is available:
```powershell
py -0
```

2. Navigate to the AI service directory:
```powershell
cd "C:\Users\ADARSH S\Desktop\project\neo1\backend\ai_service"
```

3. Install PyTorch with CUDA for Python 3.11:
```powershell
py -3.11 -m pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

4. Install remaining dependencies for Python 3.11:
```powershell
py -3.11 -m pip install fastapi uvicorn[standard] diffusers transformers accelerate safetensors pillow
```

5. Verify CUDA is available:
```powershell
py -3.11 -c "import torch; print('CUDA available:', torch.cuda.is_available())"
```

You should see: `CUDA available: True`

### 7.3 Configure AI Service

The service uses these environment variables (can be set in system environment or .env):
```
AI_PYTHON_URL=http://localhost:8000
SDXL_MODEL_ID=stabilityai/stable-diffusion-xl-base-1.0
```

### 7.4 Start AI Service

**Important:** Use Python 3.11 for GPU support:
```powershell
cd "C:\Users\ADARSH S\Desktop\project\neo1\backend\ai_service"
py -3.11 -m uvicorn server:app --reload --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
[ai_service] Loading model: stabilityai/stable-diffusion-xl-base-1.0 (dtype=torch.float16)
[ai_service] Model moved to CUDA.  # (if GPU available)
[ai_service] Model loaded successfully.
```

**Note**: First run will download the Stable Diffusion model (~6-7GB). This may take several minutes.

### 7.5 Verify AI Service

Test the health endpoint:
```powershell
irm http://localhost:8000/health
```

Expected response:
```json
{"ok": true, "model": "stabilityai/stable-diffusion-xl-base-1.0"}
```

### 7.6 Verify AI Integration with Backend

Test from the backend:
```powershell
irm http://localhost:5000/api/ai/health
```

---

## 🔧 Common Issues & Solutions

### Issue: MongoDB Connection Failed
**Solution:**
- Check if MongoDB is running
- Verify connection string in `.env`
- For Atlas: Check IP whitelist and credentials

### Issue: Port Already in Use
**Solution:**
- Change PORT in `.env` (backend)
- Or kill process using port 5000:
  ```bash
  # Windows
  netstat -ano | findstr :5000
  taskkill /PID <PID> /F
  ```

### Issue: Module Not Found
**Solution:**
- Delete `node_modules` folder
- Delete `package-lock.json`
- Run `npm install` again

### Issue: No module named 'uvicorn'
**Solution:**
Make sure you're in the project directory with venv activated, then install uvicorn directly:
```powershell
pip install uvicorn[standard]
```

### Issue: CORS Errors
**Solution:**
- Verify backend is running on port 5000
- Check `vite.config.js` proxy configuration
- Ensure frontend is using `/api` prefix

### Issue: Cannot Find Module
**Solution:**
- Check file paths are correct
- Verify all files are in correct directories
- Reinstall dependencies

### Issue: AI Studio Not Working
**Solution:**
1. Verify Python AI service is running on port 8000:
   ```powershell
   irm http://localhost:8000/health
   ```
2. Verify backend can reach AI service:
   ```powershell
   irm http://localhost:5000/api/ai/health
   ```
3. Check if PyTorch is installed:
   ```powershell
   py -c "import torch; print(torch.__version__)"
   ```
4. If using GPU, verify CUDA is available:
   ```powershell
   py -c "import torch; print(torch.cuda.is_available())"
   ```
5. Check AI service logs for model loading errors

### Issue: Out of Memory (GPU)
**Solution:**
- Reduce image dimensions in AI Studio (try 512x512 instead of 1024x1024)
- Reduce inference steps
- Set `SDXL_CPU_OFFLOAD=1` environment variable

### Issue: Model Download Failing
**Solution:**
- Check internet connection
- Ensure you have at least 10GB free disk space
- The model downloads to `~/.cache/huggingface/`

---

## 📝 File Checklist

Before running, ensure these files exist:

### Backend Files
- [ ] `backend/package.json`
- [ ] `backend/server.js`
- [ ] `backend/.env` (create from .env.example)
- [ ] `backend/models/User.js`
- [ ] `backend/models/Artwork.js`
- [ ] `backend/middleware/auth.js`
- [ ] `backend/routes/auth.js`
- [ ] `backend/routes/artworks.js`
- [ ] `backend/routes/users.js`
- [ ] `backend/routes/artists.js`
- [ ] `backend/routes/admin.js`
- [ ] `backend/routes/ai.js`
- [ ] `backend/scripts/seed.js`
- [ ] `backend/ai_service/server.py`
- [ ] `backend/ai_service/requirements.txt`

### Frontend Files
- [ ] `frontend/package.json`
- [ ] `frontend/vite.config.js`
- [ ] `frontend/tailwind.config.js`
- [ ] `frontend/postcss.config.js`
- [ ] `frontend/index.html`
- [ ] `frontend/src/main.jsx`
- [ ] `frontend/src/App.jsx`
- [ ] All page components in `frontend/src/pages/`
- [ ] All components in `frontend/src/components/`
- [ ] `frontend/src/contexts/AuthContext.jsx`
- [ ] `frontend/src/utils/api.js`

---

## 🚀 Production Deployment

### Backend
1. Set production environment variables
2. Use `npm start` instead of `npm run dev`
3. Deploy to hosting service (Heroku, Railway, etc.)

### Frontend
1. Build: `npm run build`
2. Deploy `dist/` folder to hosting (Vercel, Netlify, etc.)
3. Update API URLs in production environment

---

## 📞 Need Help?

1. Check README.md for detailed documentation
2. Review error messages carefully
3. Verify all prerequisites are installed
4. Check file paths and structure
5. Review API endpoint documentation

---

## ✅ Verification Checklist

After setup, verify:
- [ ] Backend server starts without errors
- [ ] Frontend server starts without errors
- [ ] Can access `http://localhost:3000`
- [ ] Can access `http://localhost:5000/api/auth/me` (returns error, but server responds)
- [ ] MongoDB connection successful
- [ ] Can register new user
- [ ] Can login with credentials
- [ ] Database has seed data (if seeded)
- [ ] AI service running on port 8000
- [ ] AI service health check passes (`irm http://localhost:8000/health`)
- [ ] AI Studio generates images (requires GPU or patience for CPU)

---

**Setup Complete!** 🎉

Now you're ready to develop and customize NeoGallery!
