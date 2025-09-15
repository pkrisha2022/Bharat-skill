#!/usr/bin/env python3
"""
Simple Python backend server for Bharat Skill Job Portal
This server provides the same API endpoints as the Node.js version
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import uuid
import hashlib
import datetime
from functools import wraps

app = Flask(__name__)
CORS(app)

# In-memory database
users = []
jobs = []
applications = []
interviews = []
resumes = []

# Sample data
def init_sample_data():
    global users, jobs
    
    # Sample users
    users.extend([
        {
            "id": str(uuid.uuid4()),
            "email": "john@example.com",
            "password": hashlib.sha256("password".encode()).hexdigest(),
            "firstName": "John",
            "lastName": "Doe",
            "userType": "jobseeker",
            "phone": "+1234567890",
            "location": "New York, NY",
            "skills": ["JavaScript", "React", "Node.js", "Python"],
            "experience": [
                {
                    "title": "Frontend Developer",
                    "company": "Tech Corp",
                    "duration": "2 years",
                    "description": "Developed responsive web applications using React and JavaScript"
                }
            ],
            "education": [
                {
                    "degree": "Bachelor of Computer Science",
                    "institution": "University of Technology",
                    "year": "2020"
                }
            ],
            "preferences": {
                "jobTypes": ["full-time", "remote"],
                "locations": ["New York", "Remote"],
                "salaryRange": {"min": 60000, "max": 100000},
                "remoteWork": True
            },
            "createdAt": datetime.datetime.now().isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "email": "jane@company.com",
            "password": hashlib.sha256("password".encode()).hexdigest(),
            "firstName": "Jane",
            "lastName": "Smith",
            "userType": "employer",
            "phone": "+1234567891",
            "location": "San Francisco, CA",
            "company": "Innovation Labs",
            "createdAt": datetime.datetime.now().isoformat()
        }
    ])
    
    # Sample jobs
    jobs.extend([
        {
            "id": str(uuid.uuid4()),
            "title": "Senior React Developer",
            "company": "Innovation Labs",
            "description": "We are looking for a senior React developer to join our team and build amazing user experiences.",
            "requirements": ["5+ years React experience", "Strong JavaScript skills", "Experience with Redux"],
            "skills": ["React", "JavaScript", "Redux", "TypeScript", "CSS"],
            "location": "San Francisco, CA",
            "remoteWork": True,
            "jobType": "full-time",
            "salaryRange": {"min": 120000, "max": 160000},
            "experienceLevel": "senior",
            "category": "Technology",
            "employerId": users[1]["id"],
            "benefits": ["Health Insurance", "401k", "Flexible Hours", "Remote Work"],
            "applicationDeadline": (datetime.datetime.now() + datetime.timedelta(days=30)).isoformat(),
            "status": "active",
            "createdAt": datetime.datetime.now().isoformat()
        },
        {
            "id": str(uuid.uuid4()),
            "title": "Full Stack Developer",
            "company": "Tech Startup Inc",
            "description": "Join our fast-growing startup as a full-stack developer working with modern technologies.",
            "requirements": ["3+ years full-stack experience", "Node.js and React knowledge", "Database experience"],
            "skills": ["Node.js", "React", "MongoDB", "Express", "JavaScript"],
            "location": "Remote",
            "remoteWork": True,
            "jobType": "full-time",
            "salaryRange": {"min": 80000, "max": 120000},
            "experienceLevel": "mid",
            "category": "Technology",
            "employerId": users[1]["id"],
            "benefits": ["Equity", "Health Insurance", "Learning Budget"],
            "applicationDeadline": (datetime.datetime.now() + datetime.timedelta(days=45)).isoformat(),
            "status": "active",
            "createdAt": datetime.datetime.now().isoformat()
        }
    ])

# Authentication decorator
def require_auth(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization')
        if not auth_header:
            return jsonify({'success': False, 'message': 'Access token required'}), 401
        
        try:
            token = auth_header.split(' ')[1]  # Bearer TOKEN
            # Simple token validation (in real app, use JWT)
            user_id = token  # For demo, token is just user ID
            user = next((u for u in users if u['id'] == user_id), None)
            if not user:
                return jsonify({'success': False, 'message': 'Invalid token'}), 403
            request.user = user
        except:
            return jsonify({'success': False, 'message': 'Invalid token'}), 403
        
        return f(*args, **kwargs)
    return decorated_function

# Routes
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'success': True,
        'message': 'Bharat Skill API is running',
        'timestamp': datetime.datetime.now().isoformat()
    })

@app.route('/api/auth/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        firstName = data.get('firstName')
        lastName = data.get('lastName')
        userType = data.get('userType', 'jobseeker')
        
        # Check if user already exists
        existing_user = next((u for u in users if u['email'] == email), None)
        if existing_user:
            return jsonify({
                'success': False,
                'message': 'User already exists with this email'
            }), 400
        
        # Create new user
        user_id = str(uuid.uuid4())
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        new_user = {
            'id': user_id,
            'email': email,
            'password': hashed_password,
            'firstName': firstName,
            'lastName': lastName,
            'userType': userType,
            'phone': data.get('phone', ''),
            'location': data.get('location', ''),
            'skills': [],
            'experience': [],
            'education': [],
            'preferences': {
                'jobTypes': [],
                'locations': [],
                'salaryRange': {'min': 0, 'max': 0},
                'remoteWork': False
            },
            'createdAt': datetime.datetime.now().isoformat()
        }
        
        users.append(new_user)
        
        # Generate simple token (user ID)
        token = user_id
        
        return jsonify({
            'success': True,
            'message': 'User registered successfully',
            'data': {
                'user': {
                    'id': new_user['id'],
                    'email': new_user['email'],
                    'firstName': new_user['firstName'],
                    'lastName': new_user['lastName'],
                    'userType': new_user['userType']
                },
                'token': token
            }
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Registration failed'
        }), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')
        
        # Find user
        user = next((u for u in users if u['email'] == email), None)
        if not user:
            return jsonify({
                'success': False,
                'message': 'Invalid credentials'
            }), 401
        
        # Verify password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        if user['password'] != hashed_password:
            return jsonify({
                'success': False,
                'message': 'Invalid credentials'
            }), 401
        
        # Generate simple token (user ID)
        token = user['id']
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'data': {
                'user': {
                    'id': user['id'],
                    'email': user['email'],
                    'firstName': user['firstName'],
                    'lastName': user['lastName'],
                    'userType': user['userType']
                },
                'token': token
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Login failed'
        }), 500

@app.route('/api/user/profile', methods=['GET'])
@require_auth
def get_profile():
    user = request.user
    # Remove password from response
    user_profile = {k: v for k, v in user.items() if k != 'password'}
    return jsonify({
        'success': True,
        'data': user_profile
    })

@app.route('/api/jobs', methods=['GET'])
def get_jobs():
    try:
        search = request.args.get('search', '')
        location = request.args.get('location', '')
        job_type = request.args.get('jobType', '')
        experience_level = request.args.get('experienceLevel', '')
        
        filtered_jobs = [job for job in jobs if job['status'] == 'active']
        
        if search:
            filtered_jobs = [job for job in filtered_jobs 
                           if search.lower() in job['title'].lower() 
                           or search.lower() in job['description'].lower()
                           or search.lower() in job['company'].lower()]
        
        if location:
            filtered_jobs = [job for job in filtered_jobs 
                           if location.lower() in job['location'].lower() 
                           or job['remoteWork']]
        
        if job_type:
            filtered_jobs = [job for job in filtered_jobs if job['jobType'] == job_type]
        
        if experience_level:
            filtered_jobs = [job for job in filtered_jobs if job['experienceLevel'] == experience_level]
        
        return jsonify({
            'success': True,
            'data': filtered_jobs,
            'total': len(filtered_jobs)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to fetch jobs'
        }), 500

@app.route('/api/jobs/recommended', methods=['GET'])
@require_auth
def get_recommended_jobs():
    try:
        user = request.user
        limit = int(request.args.get('limit', 10))
        
        # Simple matching algorithm
        user_skills = set(user.get('skills', []))
        recommended_jobs = []
        
        for job in jobs:
            if job['status'] != 'active':
                continue
                
            job_skills = set(job.get('skills', []))
            matching_skills = len(user_skills.intersection(job_skills))
            total_skills = len(job_skills)
            
            if total_skills > 0:
                match_score = int((matching_skills / total_skills) * 100)
                job_with_score = job.copy()
                job_with_score['matchScore'] = match_score
                recommended_jobs.append(job_with_score)
        
        # Sort by match score and limit results
        recommended_jobs.sort(key=lambda x: x['matchScore'], reverse=True)
        recommended_jobs = recommended_jobs[:limit]
        
        return jsonify({
            'success': True,
            'data': recommended_jobs,
            'total': len(recommended_jobs)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to get recommended jobs'
        }), 500

@app.route('/api/applications', methods=['GET'])
@require_auth
def get_applications():
    try:
        user = request.user
        user_applications = [app for app in applications if app['userId'] == user['id']]
        
        # Enrich with job details
        enriched_applications = []
        for app in user_applications:
            job = next((j for j in jobs if j['id'] == app['jobId']), None)
            if job:
                enriched_app = app.copy()
                enriched_app['job'] = job
                enriched_applications.append(enriched_app)
        
        return jsonify({
            'success': True,
            'data': enriched_applications,
            'total': len(enriched_applications)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to fetch applications'
        }), 500

@app.route('/api/resumes', methods=['GET'])
@require_auth
def get_resumes():
    try:
        user = request.user
        user_resumes = [resume for resume in resumes if resume['userId'] == user['id']]
        
        return jsonify({
            'success': True,
            'data': user_resumes,
            'total': len(user_resumes)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to fetch resumes'
        }), 500

@app.route('/api/resumes', methods=['POST'])
@require_auth
def create_resume():
    try:
        user = request.user
        data = request.get_json()
        
        new_resume = {
            'id': str(uuid.uuid4()),
            'userId': user['id'],
            'title': data.get('title', 'My Resume'),
            'content': data.get('content', ''),
            'skills': user.get('skills', []),
            'experience': user.get('experience', []),
            'education': user.get('education', []),
            'isDefault': False,
            'createdAt': datetime.datetime.now().isoformat()
        }
        
        resumes.append(new_resume)
        
        return jsonify({
            'success': True,
            'message': 'Resume created successfully',
            'data': new_resume
        }), 201
        
    except Exception as e:
        return jsonify({
            'success': False,
            'message': 'Failed to create resume'
        }), 500

if __name__ == '__main__':
    print("🚀 Starting Bharat Skill Job Portal API server...")
    init_sample_data()
    print("📚 Sample data initialized")
    print("🔐 Demo accounts created:")
    print("   Job Seeker: john@example.com / password")
    print("   Employer: jane@company.com / password")
    print("🌐 Server will run on http://localhost:5000")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
