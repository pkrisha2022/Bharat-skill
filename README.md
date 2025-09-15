# 🚀 Bharat Skill Job Portal

A comprehensive job portal with smart resume builder, AI interview simulator, and job matching engine.

## 🎯 Features

### Job Portal Features
- ✅ **User Authentication** - Login/Register for job seekers and employers
- ✅ **Smart Resume Builder** - Auto-fill with AI-powered content generation
- ✅ **Interview Simulator** - AI chatbot for practice interviews
- ✅ **Job Matching Engine** - Intelligent job recommendations
- ✅ **Application Tracker** - Track job applications and status
- ✅ **Employer Dashboard** - Post jobs and manage candidates

### Skill Development Platform
- ✅ **Modular Courses** - NSQF-aligned courses with progress tracking
- ✅ **Mock Tests & Quizzes** - Auto-evaluated with instant feedback
- ✅ **Skill Progress Dashboard** - Visual charts showing growth over time
- ✅ **Offline Mode** - Downloadable PDFs and videos for low-bandwidth users
- ✅ **Multilingual Support** - Hindi, Gujarati, Tamil, and English
- ✅ **Certification System** - NSQF-compliant certificates upon completion

### Technical Features
- ✅ **Responsive Design** - Works on all devices
- ✅ **Progressive Web App** - Works offline with cached content
- ✅ **Real-time Updates** - Live progress tracking and notifications

## 🚀 Quick Start

### Option 1: HTML Demo (No Installation Required)

1. **Open the files directly in your browser:**
   - `navigation.html` - **START HERE** - Complete navigation overview
   - `login-demo.html` - Login page with working authentication
   - `dashboard-demo.html` - Full dashboard interface (connected to login)
   - `demo.html` - Resume builder with preview
   - `courses-demo.html` - Skill development platform (connected to dashboard)
   - `mock-test-demo.html` - Mock tests and quizzes (connected to dashboard)
   - `offline-demo.html` - Offline learning mode (connected to dashboard)
   - `backend-simulator.html` - Backend API simulator

2. **Demo Accounts:**
   - **Job Seeker**: `john@example.com` / `password`
   - **Employer**: `jane@company.com` / `password`

### Option 2: Full Backend (Requires Installation)

#### With Node.js:
```bash
npm install
npm run dev
```

#### With Python:
```bash
pip install -r requirements.txt
python server.py
```

## 📁 File Structure

```
project/
├── 📄 HTML Demo Files
│   ├── backend-simulator.html    # Backend API simulator
│   ├── login-demo.html          # Login page
│   ├── dashboard-demo.html      # Dashboard interface
│   └── demo.html               # Resume builder
├── 🖥️ Backend Files
│   ├── server.py               # Python backend server
│   ├── server/app.js           # Node.js backend server
│   ├── server/models.js        # Database models
│   └── requirements.txt        # Python dependencies
├── ⚛️ Frontend Files
│   ├── src/                    # React application
│   ├── src/components/         # UI components
│   └── src/contexts/          # React contexts
└── 📋 Documentation
    └── README.md              # This file
```

## 🎮 How to Test

### 1. **START HERE - Navigation Overview**
- Open `navigation.html` in Chrome
- See complete platform overview and connections
- Access all features from one central location

### 2. **Complete User Journey**
- **Login**: Open `login-demo.html` and use demo accounts
- **Dashboard**: After login, automatically redirected to `dashboard-demo.html`
- **Skill Development**: Click "Skill Development" tab or direct links to courses
- **Navigation**: All pages have "Dashboard" buttons to return to main interface

### 3. **Connected Features**
- **Job Portal**: Dashboard → Resume Builder → Interview Practice
- **Skill Development**: Dashboard → Courses → Mock Tests → Offline Mode
- **Progress Tracking**: Available from all skill development pages
- **Multilingual**: Language switching works across all course pages

### 4. **Demo Accounts (Use These)**
- **Job Seeker**: `john@example.com` / `password`
- **Employer**: `jane@company.com` / `password`

### 5. **Key Features to Test**
- ✅ **Authentication Flow**: Login → Dashboard → All Features
- ✅ **Cross-Navigation**: Dashboard buttons on all pages
- ✅ **Skill Development**: Courses → Tests → Offline Mode
- ✅ **Multilingual Support**: Language switching in courses
- ✅ **Progress Tracking**: Visual charts and analytics
- ✅ **Offline Capability**: Download and sync functionality

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration

### User Management
- `GET /api/user/profile` - Get user profile
- `PUT /api/user/profile` - Update user profile

### Jobs
- `GET /api/jobs` - Get all jobs
- `GET /api/jobs/recommended` - Get recommended jobs
- `POST /api/jobs` - Create job (employer)

### Applications & Resumes
- `GET /api/applications` - Get user applications
- `POST /api/applications` - Apply for job
- `GET /api/resumes` - Get user resumes
- `POST /api/resumes` - Create resume

### Interviews
- `POST /api/interviews/ai-simulator/start` - Start AI interview
- `POST /api/interviews/ai-simulator/evaluate` - Evaluate answer

## 🎨 UI Features

- **Modern Design** - Clean, professional interface
- **Responsive Layout** - Works on desktop, tablet, and mobile
- **Interactive Elements** - Hover effects, animations, loading states
- **Form Validation** - Real-time input validation
- **Error Handling** - User-friendly error messages
- **Success Feedback** - Clear success notifications

## 🔐 Security Features

- **Password Hashing** - Secure password storage
- **JWT Tokens** - Secure authentication
- **Input Validation** - Prevent malicious input
- **CORS Protection** - Cross-origin request security

## 🚀 Deployment

### For Production:
1. Install Node.js or Python
2. Set up a real database (MongoDB/PostgreSQL)
3. Configure environment variables
4. Deploy to cloud platform (Heroku, AWS, etc.)

### For Development:
- Use the HTML demo files for immediate testing
- No installation required
- All features work in browser

## 📞 Support

If you need help:
1. Check the demo accounts work
2. Open browser developer tools for errors
3. Try the backend simulator first
4. Test each component individually

## 🎉 Success!

Your job portal is ready! The HTML demo files provide a fully functional experience without any installation required. Just open them in Chrome and start testing! 🚀
