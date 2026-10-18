# NeoGallery - AI Art Gallery Platform

## Complete Project Summary

A full-stack web application for creating, sharing, and discovering AI-generated and artist-uploaded artworks.

---

## 📁 Complete File Structure

```
project/
├── README.md (this file)
│
├── backend/
│   ├── package.json
│   ├── .env.example
│   ├── .gitignore
│   ├── server.js
│   │
│   ├── models/
│   │   ├── User.js
│   │   └── Artwork.js
│   │
│   ├── routes/
│   │   ├── auth.js
│   │   ├── artworks.js
│   │   ├── users.js
│   │   ├── artists.js
│   │   ├── admin.js
│   │   └── ai.js
│   │
│   ├── middleware/
│   │   └── auth.js
│   │
│   └── scripts/
│       └── seed.js
│
└── frontend/
    ├── package.json
    ├── vite.config.js
    ├── tailwind.config.js
    ├── postcss.config.js
    ├── index.html
    ├── .gitignore
    │
    └── src/
        ├── main.jsx
        ├── App.jsx
        ├── App.css
        ├── index.css
        │
        ├── components/
        │   ├── Navbar.jsx
        │   └── PrivateRoute.jsx
        │
        ├── pages/
        │   ├── Home.jsx
        │   ├── Login.jsx
        │   ├── Register.jsx
        │   ├── Gallery.jsx
        │   ├── ArtworkDetail.jsx
        │   ├── AIStudio.jsx
        │   ├── ArtistProfile.jsx
        │   ├── ArtistDashboard.jsx
        │   ├── UserProfile.jsx
        │   └── AdminDashboard.jsx
        │
        ├── contexts/
        │   └── AuthContext.jsx
        │
        └── utils/
            └── api.js
```

**Total: 34 files** (excluding this README)

---

## 🚀 Quick Start Guide

### Prerequisites
- Node.js (v16 or higher)
- MongoDB (local installation or MongoDB Atlas)
- npm or yarn

### Step 1: Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env` file (copy from `.env.example`):
```bash
copy .env.example .env
```

4. Update `.env` with your configuration:
```env
PORT=5000
MONGODB_URI=mongodb://127.0.0.1:27017/neogallery
JWT_SECRET=your_super_secret_jwt_key_change_this_in_production
JWT_EXPIRE=7d
NODE_ENV=development
AI_API_KEY=your_ai_api_key_here
AI_API_URL=https://api.openai.com/v1/images/generations
```

5. Make sure MongoDB is running

6. Start the AI service (required for real image generation):
```bash
cd ai_service
uvicorn server:app --host 0.0.0.0 --port 8000 --reload
```

7. Verify AI service is running:
```bash
curl http://localhost:8000/health
```

8. (Optional) Seed the database:
```bash
npm run seed
```

9. Start the backend server:
```bash
npm run dev
```

Backend will run on `http://localhost:5000`

### Step 2: Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

---

## 📋 Sample Accounts (After Seeding)

- **Admin**: `admin@neogallery.com` / `password123`
- **Artist**: `artist1@neogallery.com` / `password123`
- **Artist (New)**: `pixelmuse02@example.com` / `Muse#456`
- **Artist (New)**: `canvasking03@example.com` / `King@789`
- **Viewer**: `viewer1@neogallery.com` / `viewer123`

---

## 🔧 Technology Stack

### Backend
- **Node.js** - Runtime environment
- **Express.js** - Web framework
- **MongoDB** - Database
- **Mongoose** - ODM
- **JWT** - Authentication
- **bcryptjs** - Password hashing
- **express-validator** - Input validation

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **React Router** - Routing
- **Axios** - HTTP client
- **React Icons** - Icon library
- **Framer Motion** - Animation library (integration support)
- **Cubic-Bezier Timings** - Custom premium transition curves

---

## 📡 API Endpoints Summary

### Authentication (`/api/auth`)
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Artworks (`/api/artworks`)
- `GET /api/artworks` - Get all artworks (with filters)
- `GET /api/artworks/:id` - Get single artwork
- `POST /api/artworks` - Create artwork (Artist/Admin)
- `PUT /api/artworks/:id` - Update artwork
- `DELETE /api/artworks/:id` - Delete artwork
- `POST /api/artworks/:id/like` - Like/Unlike artwork
- `POST /api/artworks/:id/comments` - Add comment

### Users (`/api/users`)
- `GET /api/users/profile/:id` - Get user profile
- `PUT /api/users/profile` - Update profile
- `POST /api/users/follow/:id` - Follow/Unfollow user
- `GET /api/users/interactions` - Get interaction history

### Artists (`/api/artists`)
- `GET /api/artists` - Get all artists
- `GET /api/artists/:id/portfolio` - Get artist portfolio

### AI (`/api/ai`)
- `POST /api/ai/generate` - Generate AI artwork
- `GET /api/ai/generations` - Get user's AI generations

### Admin (`/api/admin`)
- `GET /api/admin/stats` - Get platform statistics
- `GET /api/admin/users` - Get all users
- `PUT /api/admin/users/:id` - Update user
- `DELETE /api/admin/users/:id` - Delete user
- `GET /api/admin/artworks` - Get all artworks (including pending)
- `PUT /api/admin/artworks/:id/approve` - Approve artwork
- `DELETE /api/admin/artworks/:id` - Delete artwork
- `DELETE /api/admin/comments/:artworkId/:commentId` - Delete comment

---

## ✨ Features

### 🔐 Authentication & Authorization
- User registration and login with JWT
- Role-based access control (Admin, Artist, Viewer)
- Secure password hashing with bcrypt
- Protected routes and middleware

### 🎨 AI Studio
- Text-to-image AI art generation
- Prompt-based artwork creation
- Download and share generated images
- Store generation metadata
- Mock API ready for real AI integration

### 👨‍🎨 Artist Module
- Artist profile creation and editing
- Upload, update, and delete artworks
- Portfolio display with stats
- **Custom Avatar Uploads**: Profile photo management via Multer for a personalized identity

### 🎬 Immersive Experience (New)
- **3D Landing Page Slider**: Cinematic hero slider with ambient blurred backdrops, orientation correction for portrait art, and staggered "waterfall" text reveal animations.
- **Elite Creators Carousel**: High-performance flex-based artist carousel with 3D perspective, interactive card expansion, and "jump-to-active" navigation.
- **Curated Exhibitions Panning Grid**: Innovative 4x4 interactive image grid (512x512) with smooth panning, mouse-wheel zoom, and full-screen artwork exploration.
- **High-Fidelity UI**: Premium dark mode design with glassmorphism, gold-gradient accents, and refined micro-interactions.
- Engagement metrics tracking (likes, views, comments)
- Artwork approval system

### 👁️ Viewer Module
- Browse AI-generated and artist-uploaded artworks
- Advanced filtering and search
- View artwork details
- Like and comment on artworks
- Follow/unfollow artists
- Interaction history tracking

### 👑 Admin Module
- User and artist management (CRUD)
- Artwork moderation and approval
- System analytics and reports
- Content quality control
- Comment moderation

---

## 🔑 Key Features Implemented

1. **Role-Based Access Control**
   - Three roles: Admin, Artist, Viewer
   - Route protection based on roles
   - Different UI based on user role

2. **RESTful API**
   - Well-structured endpoints
   - Proper HTTP methods
   - Request validation
   - Error handling

3. **Database Models**
   - User model with profiles and relationships
   - Artwork model with likes, comments, views
   - Interaction history tracking

4. **Responsive UI**
   - Mobile-friendly design
   - Modern Tailwind CSS styling
   - Clean and intuitive interface

5. **Error Handling**
   - Consistent error responses
   - Loading states
   - User-friendly error messages

---

## 🔌 AI Integration

The current implementation uses a **mock AI image generation API**. To integrate with a real AI service:

### OpenAI DALL-E Integration Example:

Update `backend/routes/ai.js` - Replace the `generateAIImage` function:

```javascript
const axios = require('axios');

const generateAIImage = async (prompt) => {
  const response = await axios.post(
    'https://api.openai.com/v1/images/generations',
    {
      model: 'dall-e-3',
      prompt: prompt,
      n: 1,
      size: '1024x1024'
    },
    {
      headers: {
        'Authorization': `Bearer ${process.env.AI_API_KEY}`,
        'Content-Type': 'application/json'
      }
    }
  );
  
  return {
    imageUrl: response.data.data[0].url,
    model: 'dall-e-3',
    prompt: prompt
  };
};
```

### Stable Diffusion Integration:

Use Hugging Face API or local deployment and update the generation endpoint accordingly.

---

## 📦 Package Dependencies

### Backend (`backend/package.json`)
```json
{
  "express": "^4.18.2",
  "mongoose": "^7.5.0",
  "bcryptjs": "^2.4.3",
  "jsonwebtoken": "^9.0.2",
  "dotenv": "^16.3.1",
  "cors": "^2.8.5",
  "multer": "^1.4.5-lts.1",
  "express-validator": "^7.0.1"
}
```

### Frontend (`frontend/package.json`)
```json
{
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "react-router-dom": "^6.16.0",
  "axios": "^1.5.0",
  "react-icons": "^4.11.0"
}
```

---

## 🛠️ Development Scripts

### Backend
- `npm start` - Start production server
- `npm run dev` - Start development server with nodemon
- `npm run seed` - Seed database with sample data

### Frontend
- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build

---

## 🌐 Deployment Guide

### Backend Deployment
1. Set environment variables on hosting platform
2. Ensure MongoDB connection string is configured
3. Deploy to platforms like:
   - Heroku
   - Railway
   - DigitalOcean
   - AWS

### Frontend Deployment
1. Build production bundle:
   ```bash
   npm run build
   ```
2. Deploy `dist` folder to:
   - Vercel
   - Netlify
   - GitHub Pages
   - AWS S3 + CloudFront

### MongoDB Setup
- Use MongoDB Atlas for cloud database
- Update `MONGODB_URI` in backend `.env` with Atlas connection string

---

## 🔒 Security Considerations

- ✅ Change `JWT_SECRET` to a strong random string in production
- ✅ Use HTTPS in production
- ✅ Implement rate limiting for API endpoints
- ✅ Add input validation and sanitization (already implemented)
- ✅ Implement proper CORS configuration
- ✅ Use environment variables for sensitive data
- ✅ Regularly update dependencies
- ✅ Password hashing with bcrypt

---

## 📝 Database Schema

### User Model
- username, email, password
- role (viewer, artist, admin)
- profile (firstName, lastName, bio, avatar, socialLinks)
- followers, following arrays
- interactionHistory array
- isActive flag

### Artwork Model
- title, description, imageUrl
- category, tags
- artist (reference to User)
- isAIGenerated, aiPrompt, aiModel
- likes, comments arrays
- views counter
- isApproved, isFeatured flags
- metadata (dimensions, fileSize, format)

---

## 🚧 Future Enhancements

- [ ] Image upload functionality (currently uses URLs)
- [ ] Advanced search and filtering
- [ ] Collections and favorites
- [ ] Social sharing features
- [ ] Email notifications
- [ ] Payment integration for premium features
- [ ] Advanced analytics dashboard
- [ ] Real-time notifications
- [ ] Mobile app development
- [ ] Image compression and optimization
- [ ] Multiple image formats support

---

## 🐛 Troubleshooting

### MongoDB Connection Issues
- Ensure MongoDB is running
- Check connection string in `.env`
- Verify MongoDB port (default: 27017)

### Port Already in Use
- Change PORT in `.env` file
- Kill process using the port

### Module Not Found Errors
- Run `npm install` in both backend and frontend
- Check Node.js version (v16+)

### CORS Issues
- Check CORS configuration in `backend/server.js`
- Verify frontend URL in CORS settings

---

## 📄 License

This project is open source and available under the MIT License.

---

## 👥 Support

For issues and questions:
1. Check this README for common solutions
2. Review the code comments
3. Check the API endpoint documentation above

---

## 📌 Important Notes

1. **Environment Variables**: Always use `.env` file, never commit secrets to version control
2. **Database**: Make sure MongoDB is running before starting the backend
3. **AI API**: Currently uses mock implementation - replace with real API for production
4. **Image URLs**: Currently accepts external URLs - implement file upload for production
5. **JWT Secret**: Change default secret in production

---

## ✅ Project Checklist

- [x] Backend server setup
- [x] Database models (User, Artwork)
- [x] Authentication with JWT
- [x] All API routes
- [x] Frontend React app
- [x] All pages and components
- [x] Responsive design
- [x] Role-based access control
- [x] Seed data script
- [x] Error handling
- [x] Documentation

---

**Project Status**: ✅ Complete and Ready for Development

**Last Updated**: May 2026

**Version**: 1.1.0

---

## 🎯 Getting Started Checklist

- [ ] Install Node.js (v16+)
- [ ] Install MongoDB
- [ ] Clone/download project files
- [ ] Install backend dependencies (`cd backend && npm install`)
- [ ] Install frontend dependencies (`cd frontend && npm install`)
- [ ] Create `.env` file in backend
- [ ] Start MongoDB service
- [ ] Run seed script (optional)
- [ ] Start backend server
- [ ] Start frontend server
- [ ] Open browser to `http://localhost:3000`

---

**Enjoy building with NeoGallery! 🎨**
