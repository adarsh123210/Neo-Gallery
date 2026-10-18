# NeoGallery: Project Architecture & Evaluation Guide

This document is designed to serve as a comprehensive reference guide for your project evaluation and viva. It explains the architecture, the technology stack, the role of different utilities, and how the AI integration functions as part of the system.

## 1. Project Overview

**NeoGallery** is an advanced, gallery-standard exhibition platform designed to provide a high-end immersive experience for digital art. It acts as a bridge between traditional art appreciation and cutting-edge generative AI by integrating a dedicated AI Studio workflow.

**Core Features:**
- **Role-Based Access Control (RBAC):** Distinct roles for Viewers, Artists, and Admins.
- **Immersive User Interface:** Built with GSAP and Vanta.js for high-fidelity animations, 3D sliders, and interactive backgrounds.
- **Generative AI Studio:** An integrated suite allowing authorized users to prompt and generate images using deep learning models seamlessly.
- **Artwork Management:** Full CRUD operations for artworks, including likes, comments, favoring, and administrative approvals.

---

## 2. System Architecture

The project utilizes a modern **Microservices-inspired Architecture**, segmented into three primary domains:

1. **Frontend Application (Client)**
2. **Node.js/Express Backend (API Gateway & Core Logic)**
3. **Python FastAPI Service (AI Generation Engine)**

### A. The Frontend (React + Vite)
The presentation layer is built on React using Vite as the bundler for fast HMR (Hot Module Replacement) and optimized production builds.

- **Routing:** Handled via React Router (e.g., `PrivateRoute.jsx` for protecting authenticated routes like the AI Studio and Dashboards).
- **Styling:** CSS utility classes and custom stylesheets (`index.css`, `GalaxyButton.css`). The aesthetic focus is on a premium "dark mode" feel.
- **Animations:** 
  - **GSAP (GreenSock):** Used for micro-animations, smooth page transitions, and complex DOM manipulations without the overhead of CSS.
  - **Vanta.js:** Provides WebGL-based 3D interactive backgrounds (like the "Birds" animation in the hero section) to deliver the "WOW" factor.
- **State Management & Context:** React Context API manages global states like user authentication and theme settings.

**Key Pages:**
- `Home.jsx` & `Gallery.jsx`: The immersive landing and browsing experience.
- `AIStudio.jsx`: The interface where users construct prompts to send to the AI generation pipeline.
- `AdminDashboard.jsx` & `ArtistDashboard.jsx`: Role-specific management interfaces.

### B. The Core Backend (Node.js + Express + MongoDB)
This acts as the central hub of the application. It manages data persistence, authenticates requests, and brokers communication with the AI microservice.

- **Database (MongoDB/Mongoose):** Schema-based NoSQL database. Models include `User.js` and `Artwork.js`. It utilizes references (ObjectIds) to link artworks to users (artists), likes, and comments.
- **Authentication:** JWT (JSON Web Tokens) are generated upon login/registration. The `protect` and `authorize` middlewares intercept requests to verify tokens and user roles.
- **API Routing:**
  - `auth.js`: Handles registration and login.
  - `artworks.js`: Manages artwork creation, fetching (with pagination/filters), likes, and comments.
  - `ai.js`: Acts as a bridge to the Python AI service.

### C. The AI Generation Service (Python + FastAPI)
Because deep learning models run best in Python, a separate microservice was built using FastAPI.

- **Why a separate service?** Node.js is excellent for asynchronous I/O and web routing but is not designed for heavy, synchronous mathematical computations like tensor operations needed for AI generation. Separating this prevents the main Node.js server from blocking.
- **Tech Stack:** FastAPI, PyTorch (`torch`), Hugging Face `diffusers`, `transformers`, `accelerate`.
- **Model:** Defaults to `stabilityai/stable-diffusion-xl-base-1.0` (SDXL).
- **Hardware Optimization:** 
  - Uses `torch.float16` for VRAM efficiency on GPUs.
  - Implements attention slicing and optional CPU offloading for devices with < 12GB VRAM.

---

## 3. How the AI Generation Pipeline Works (End-to-End)

If asked in the viva *“How does the AI image generation actually work from front to back?”*, use this flow:

1. **User Input (Frontend):** 
   - An authenticated artist navigates to the `AIStudio.jsx`.
   - They enter a text prompt (e.g., "A futuristic cyberpunk city") and adjust generation settings (width, height, steps).
   - A POST request is sent to the Node backend (`/api/ai/generate`).

2. **Backend Handling (Node.js):**
   - The `protect` middleware verifies the user's JWT.
   - The `/generate` route in `routes/ai.js` receives the prompt.
   - The Node server makes an internal HTTP POST request to the Python FastAPI microservice (usually running on port 8000).

3. **Inference (Python AI Service):**
   - FastAPI receives the prompt.
   - A thread lock (`pipe_lock`) is used to prevent multiple massive GPU operations from running concurrently and crashing the system with Out-Of-Memory (OOM) errors.
   - The prompt is fed into the `DiffusionPipeline` (Stable Diffusion XL).
   - Random noise is iteratively denoised over a set number of `steps` guided by the text embedding.
   - A final PNG image is generated, saved directly into the backend's `uploads/generated/` directory using a unique UUID filename.
   - The Python service returns the filename back to the Node server.

4. **Database & Response (Node.js):**
   - Node.js creates a new `Artwork` document in MongoDB.
   - It sets `isAIGenerated: true`, links the `artist` to the user's `_id`, and stores the local file URL (`/uploads/generated/...`).
   - The artwork data is returned to the Frontend.

5. **Display (Frontend):**
   - The React frontend receives the success response and updates the UI to display the newly generated masterpiece.

---

## 4. Key Utilities and Concepts to Know for Viva

* **JWT (JSON Web Tokens):** Used for stateless authentication. It allows the server to verify the user without querying the database for a session ID on every request.
* **REST API:** Representational State Transfer. The backend uses standard HTTP methods (GET, POST, PUT, DELETE) to manage resources (Artworks, Users).
* **Mongoose Middleware:** Pre-save hooks are used (e.g., hashing passwords with `bcryptjs` before saving a user, or updating `updatedAt` timestamps).
* **Cross-Origin Resource Sharing (CORS):** Since the frontend (Vite/React) and backend (Express) run on different ports during development, CORS is configured to allow the frontend to make requests to the backend API.
* **Diffusion Models:** The class of AI model used. They work by taking a field of pure static (Gaussian noise) and gradually refining it into an image based on the relationships learned during training (guided by the text prompt).

## 5. Potential Questions & Answers

**Q: Why use MongoDB instead of a SQL database like MySQL?**
> A: MongoDB's document-based structure maps perfectly to JavaScript/Node.js objects. It allows for flexible schemas, which is highly beneficial when dealing with variable metadata, changing user profiles, and nested data like comments or likes arrays.

**Q: How do you secure the application?**
> A: We secure the application using JWT for API authentication, bcrypt for hashing passwords in the database so plaintext passwords are never stored, and role-based access control (RBAC) middleware to ensure only artists or admins can access certain routes (like artwork creation).

**Q: How do you handle performance with heavy AI models?**
> A: We decoupled the AI engine into a separate Python FastAPI microservice. Inside the Python service, we utilize optimizations like `float16` precision, attention slicing, and a thread lock to manage GPU VRAM. This ensures the main Node.js web server remains fast and responsive for other users browsing the gallery.
