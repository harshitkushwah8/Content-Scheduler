# Viora - Content Scheduler & Manager
## Project Documentation

---

## Table of Contents
1. [Project Overview](#project-overview)
2. [Key Features](#key-features)
3. [Technology Stack](#technology-stack)
4. [Project Architecture](#project-architecture)
5. [Project Flow](#project-flow)
6. [Core Components](#core-components)
7. [Database Schema](#database-schema)
8. [Installation & Setup](#installation--setup)
9. [How It Works](#how-it-works)
10. [API Endpoints](#api-endpoints)
11. [Future Enhancements](#future-enhancements)

---

## Project Overview

**Viora** is an instant content scheduler and manager designed to help users manage their social media content like professionals. The application allows users to:
- Schedule posts across multiple social media platforms (Instagram, Facebook, Twitter, LinkedIn, TikTok, YouTube)
- Upload and manage media (images and videos)
- View scheduled posts in a calendar interface
- Instantly publish posts to social platforms
- Track post status in real-time

---

## Key Features

✅ **User Authentication**
- User registration and login system
- Secure password hashing
- Session management

✅ **Content Scheduling**
- Schedule posts for future dates and times
- Support for multiple social media platforms
- Media upload (images and videos)

✅ **Post Management**
- Dashboard view of all scheduled posts
- Status tracking (pending, uploaded, failed, skipped)
- Manual "Post Now" functionality
- Automatic scheduling based on time

✅ **Calendar Integration**
- Visual calendar view of scheduled posts
- FullCalendar integration for better UX

✅ **Dynamic UI**
- Rotating social media platform backgrounds
- Interactive animations and transitions
- Responsive design
- Color-coded status badges

✅ **Social Media Integration**
- Facebook API integration
- Instagram API integration (via Facebook)
- Support for additional platforms (extensible)

---

## Technology Stack

### Backend
- **Framework**: Flask (Python web framework)
- **ORM**: SQLAlchemy (database object-relational mapping)
- **Authentication**: Flask-Login with Werkzeug password hashing
- **Task Scheduling**: APScheduler (background job scheduler)
- **API Communication**: Requests library
- **Environment Management**: python-dotenv

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with animations and gradients
- **JavaScript (Vanilla)**: Interactive features and animations
- **Calendar Library**: FullCalendar v6.1.10

### Database
- **SQLite**: Lightweight relational database (default)
- **Models**: User and Post models with relationships

### APIs & Services
- **Facebook Graph API**: For publishing to Instagram and Facebook
- **Social Media Platforms**: Instagram, Facebook, Twitter, LinkedIn, TikTok, YouTube

### Development & Deployment
- **Version Control**: Git
- **Package Manager**: pip
- **Task Runner**: APScheduler (for background jobs)

---

## Project Architecture

```
viora/
├── app.py                      # Main Flask application entry point
├── models.py                   # Database models (User, Post)
├── forms.py                    # Flask-WTF forms (Register, Login, PostForm)
├── tasks.py                    # Background scheduler tasks
├── social_api.py              # Social media API integrations
├── mail_utils.py              # Email utilities
├── telegram_utils.py          # Telegram utilities
├── ai_utils.py                # AI utilities
│
├── templates/                  # Jinja2 HTML templates
│   ├── base.html              # Base template with navigation
│   ├── index.html             # Landing page
│   ├── login.html             # Login page
│   ├── register.html          # Registration page
│   ├── dashboard.html         # Dashboard with post list
│   ├── create_post.html       # Create/schedule post form
│   └── calendar.html          # Calendar view
│
├── static/                     # Static assets
│   ├── script.js              # Interactive JavaScript
│   └── uploads/
│       ├── style.css          # Main stylesheet with animations
│       └── [media files]      # User-uploaded images/videos
│
├── instance/                   # Flask instance folder
│   └── scheduler.db           # SQLite database
│
├── .env                        # Environment variables
├── requirements.txt            # Python dependencies
└── PROJECT_DOCUMENTATION.md    # This file

```

---

## Project Flow

### User Journey

```
1. LANDING PAGE
   ↓
   ├─→ [New User] → REGISTER
   │                    ↓
   │              [Create Account]
   │                    ↓
   └─→ [Existing User] → LOGIN
                            ↓
                       [Authenticate]
                            ↓
                       DASHBOARD
                            ↓
                ┌───────────┬────────────┐
                ↓           ↓            ↓
           View Posts  Create Post   View Calendar
                ↓           ↓            ↓
           [Status]  [Schedule]    [Date View]
                ↓           ↓            ↓
            Post Now    Save Post   See Events
                ↓           ↓
             Upload    Background Job
                ↓       (Every 30 sec)
            SUCCESS         ↓
                       [Time Check]
                            ↓
                       [Auto Post]
                            ↓
                        Status: Uploaded
```

### Post Publishing Flow

```
1. User creates post with:
   - Title
   - Content
   - Platform selection
   - Media upload
   - Schedule time

2. Post saved to database with status = "pending"

3. Two publishing paths:

   PATH A: Automatic (Background Job)
   ├─ APScheduler checks every 30 seconds
   ├─ Looks for pending posts where scheduled_at <= now
   ├─ Calls platform-specific posting function
   └─ Updates status to "uploaded" or "failed"

   PATH B: Manual (User Action)
   ├─ User clicks "Post Now" button
   ├─ Endpoint: POST /post/{id}/publish
   ├─ Immediately publishes to platform
   └─ Updates status to "uploaded"

4. Status updates:
   - pending → uploaded (success)
   - pending → failed (error)
   - pending → skipped (platform not supported)
```

---

## Core Components

### 1. **Authentication System** (`models.py`, `forms.py`, `app.py`)
- User registration with email validation
- Secure password hashing using Werkzeug
- Session management with Flask-Login
- User loader for maintaining sessions

### 2. **Database Models** (`models.py`)

**User Model**
```python
- id: Integer (Primary Key)
- email: String (Unique, Required)
- password_hash: String
- name: String
- created_at: DateTime
- posts: Relationship to Post model
```

**Post Model**
```python
- id: Integer (Primary Key)
- title: String
- platform: String (instagram, facebook, twitter, etc.)
- content: Text
- scheduled_at: DateTime
- created_at: DateTime
- status: String (pending, uploaded, failed, skipped)
- media_filename: String
- media_type: String (image, video)
- owner_id: Foreign Key (User)
- owner: Relationship to User model
```

### 3. **Form Management** (`forms.py`)
- RegisterForm: Email, name, password validation
- LoginForm: Email and password authentication
- PostForm: Title, platform, content, media, datetime selection

### 4. **Task Scheduler** (`tasks.py`)
- APScheduler background service
- Runs every 30 seconds
- Checks for posts ready to publish
- Handles timezone conversion
- Updates post status based on platform response

### 5. **Social Media Integration** (`social_api.py`)
- Facebook Graph API client
- Instagram posting via Facebook API
- Extensible for additional platforms
- Error handling and logging

### 6. **Frontend Components**

**CSS Animations & Effects**
- Social platform background transitions (5-second rotation)
- Platform-specific gradient backgrounds
- Interactive button animations (ripple effect, hover states)
- Status badge animations (pulsing, scaling)
- Table row hover effects
- Form input focus effects

**JavaScript Interactivity**
- Background rotation logic
- Button ripple animations
- Link hover animations
- Form scaling effects
- Smooth scrolling
- Dynamic status updates

### 7. **File Upload System**
- Secure filename handling
- File type detection (image/video)
- Storage in `static/uploads/`
- Media display in dashboard and calendar

---

## Database Schema

### Users Table
```
CREATE TABLE user (
    id INTEGER PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    name VARCHAR(120),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
```

### Posts Table
```
CREATE TABLE post (
    id INTEGER PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    platform VARCHAR(50) NOT NULL,
    content TEXT,
    scheduled_at DATETIME NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(30) DEFAULT 'pending',
    media_filename VARCHAR(255),
    media_type VARCHAR(20),
    owner_id INTEGER FOREIGN KEY,
    FOREIGN KEY (owner_id) REFERENCES user(id)
)
```

---

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- SQLite (included with Python)

### Steps

1. **Clone/Setup Project**
```bash
cd d:\svvv\content-scheduler\content-scheduler
```

2. **Create Virtual Environment** (Optional but recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### Required Packages
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.0
Flask-Login==0.6.2
Flask-WTF==1.1.1
python-dotenv==1.0.0
APScheduler==3.10.0
requests==2.31.0
Werkzeug==2.3.0
```

4. **Environment Configuration** (`.env`)
```
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///scheduler.db

# Facebook Credentials
FACEBOOK_APP_ID=853963307081554
FACEBOOK_APP_SECRET=885b64b2689fe6bd28e7c601c3e0cff0
FACEBOOK_ACCESS_TOKEN=EAAMIrNOR31IBP4lMVyrzZCQipH1yLsLTKPcruV3F0sFSJhcaN8hSPgJw5FfXL0a0HpjWkaPUWzt5c3KpjzL8NRaUGysLiK0LikQG6r2IhH49Pm6beO3XhvneGbaVZC0OKI4YzHWp6bLWmmoPrntzbJTHRr45ZB0bhkjSvtphsbPlmkpMUSNLcNy1ujZCQEwCZCvPMWL5OUo4zlDE3LA2N9uomUKqyvsqt7XcFoZAvIe7MIeTn31FoigOl60H1dLs9c20cKXZAwMdZAVJi4Ox1FZCZBi1zt6gZDZD
```

5. **Run Application**
```bash
python app.py
```

6. **Access Application**
- Open browser: `http://localhost:5000`
- Default port: 5000

---

## How It Works

### Registration Flow
1. User clicks "Register" on landing page
2. Fills in email, name, and password
3. Form validates input
4. Password hashed using Werkzeug
5. User record created in database
6. Redirect to login page

### Login Flow
1. User enters email and password
2. System retrieves user by email
3. Password compared with stored hash
4. Session created (Flask-Login)
5. Redirect to dashboard

### Post Creation Flow
1. User clicks "Create New Post"
2. Fills form: title, platform, content
3. Optional: Upload media file
4. Select schedule date/time
5. System validates form
6. Post saved with status = "pending"
7. Redirect to dashboard

### Automatic Publishing
1. APScheduler job runs every 30 seconds
2. Queries database for pending posts
3. Checks if scheduled_at <= current_time
4. For Instagram: calls `post_to_instagram(post)`
5. Updates post status based on response:
   - Success: status = "uploaded"
   - Error: status = "failed", stores error message

### Manual Publishing
1. User clicks "Post Now" button
2. Sends POST request to `/post/{id}/publish`
3. Endpoint verifies ownership
4. Calls appropriate API based on platform
5. Updates status immediately
6. Shows success/error message
7. Button disabled for 5 seconds

### Calendar View
1. User navigates to "Calendar"
2. FullCalendar loads and fetches events from `/api/events`
3. Backend returns all user's posts as events
4. Events displayed on calendar by scheduled_at date
5. Clicking event navigates to dashboard

---

## API Endpoints

### Authentication Routes
```
GET  /                    - Landing page
GET  /login              - Login form
POST /login              - Process login
GET  /register           - Registration form
POST /register           - Process registration
GET  /logout             - Logout user
```

### Content Management Routes
```
GET  /dashboard          - View all scheduled posts
GET  /post/create        - Create post form
POST /post/create        - Save new post
POST /post/{id}/publish  - Manually publish post
```

### Calendar Routes
```
GET  /calendar           - Calendar view
GET  /api/events         - Get events for calendar (JSON)
```

### Request/Response Examples

**Create Post**
```
POST /post/create
Content-Type: multipart/form-data

title: "Coffee Day"
platform: "instagram"
content: "Beautiful coffee morning!"
media: [file]
scheduled_at: "2025-11-20 12:00:00"

Response: Redirect to /dashboard
```

**Publish Post**
```
POST /post/5/publish

Response: Redirect to /dashboard
Flash message: "Post published to Instagram!"
```

**Get Calendar Events**
```
GET /api/events

Response:
[
  {
    "title": "Coffee Post",
    "start": "2025-11-20T12:00:00",
    "url": "/dashboard"
  }
]
```

---

## UI/UX Features

### Design System
- **Color Scheme**: Blue (#2a5d9f), Light gray (#f4f6fa), White
- **Typography**: Segoe UI, Arial, Helvetica
- **Spacing**: Consistent padding and margins
- **Shadows**: Subtle drop shadows for depth

### Animations
1. **Background Rotation**
   - 5-second interval rotation through platform colors
   - Smooth 0.8s transitions
   - Fixed positioning for continuous effect

2. **Button Interactions**
   - Hover: Lift effect (translateY), enhanced shadow
   - Click: Ripple animation expanding outward
   - Disabled: Gray out for 5 seconds after post

3. **Status Badges**
   - Pending: Pulsing orange animation
   - Uploaded: Scale-in animation with green
   - Failed: Solid red
   - Skipped: Gray

4. **Form Elements**
   - Focus: Scale up (1.02), blue border, shadow ring
   - Blur: Scale back to 1.0

5. **Table Rows**
   - Hover: Light background change, slight scale (1.01)
   - Load: Staggered fade-in animation

### Responsive Design
- Mobile-first approach
- Breakpoints for tablets and larger screens
- Flexible containers
- Touch-friendly buttons and controls

---

## Security Features

✅ **Authentication**
- Secure password hashing with Werkzeug
- Session-based authentication with Flask-Login
- Login required decorators on protected routes

✅ **File Upload**
- Secure filename handling
- Type validation (image/video only)
- Stored outside web root in static/uploads

✅ **Database**
- Foreign key relationships
- Cascade delete for data integrity
- User ownership verification for posts

✅ **Environment**
- Sensitive credentials in .env file
- Not committed to version control
- Loaded at runtime via python-dotenv

---

## Performance Considerations

⚡ **Optimization Strategies**
- Background task scheduler reduces UI blocking
- Database indexing on foreign keys
- Lazy loading of relationships
- Efficient query patterns (no N+1 queries)
- Static file caching with Cache-Control headers
- Minimal CSS/JS bundles

⚡ **Scalability**
- Modular component structure
- Extensible platform support
- Database-agnostic ORM layer
- Stateless API design for horizontal scaling

---

## Future Enhancements

🔮 **Planned Features**
1. **Additional Platform Support**
   - Twitter/X API integration
   - LinkedIn API integration
   - TikTok API integration
   - YouTube integration

2. **Content Management**
   - Post templates and drafts
   - Content calendar with drag-and-drop
   - Bulk scheduling
   - Post analytics and performance tracking

3. **AI Features**
   - AI-powered content suggestions
   - Hashtag generation
   - Best time prediction for posting
   - Content optimization recommendations

4. **Team Collaboration**
   - Multi-user accounts
   - Team workspaces
   - Approval workflows
   - Role-based permissions

5. **Advanced Analytics**
   - Post performance metrics
   - Engagement tracking
   - Audience insights
   - ROI calculation

6. **Mobile Application**
   - Native iOS app
   - Native Android app
   - Mobile-optimized experience

7. **Notifications**
   - Email alerts
   - Telegram bot integration
   - Slack integration
   - Push notifications

8. **Content Library**
   - Media management
   - Content asset organization
   - Reusable components
   - Brand kit management

---

## Troubleshooting

### Common Issues

**Q: Posts not being published automatically**
- Check if APScheduler is running
- Verify timezone settings
- Check social media API credentials in .env
- Review application logs for errors

**Q: Media upload fails**
- Verify `static/uploads/` directory exists and is writable
- Check file size limits
- Ensure file format is supported (jpg, png, mp4, etc.)

**Q: Login issues**
- Clear browser cookies
- Verify database exists (scheduler.db)
- Check user credentials are correct

**Q: Calendar not loading**
- Verify FullCalendar CDN is accessible
- Check browser console for JavaScript errors
- Ensure /api/events endpoint returns valid JSON

---

## Contributing

To extend Viora:

1. **Add New Platform**
   - Create function in `social_api.py`
   - Add platform option in PostForm
   - Update scheduler job in `tasks.py`

2. **Add New Feature**
   - Create appropriate route in `app.py`
   - Add template in `templates/`
   - Update CSS if needed
   - Add database migration if schema changes

3. **Bug Fixes**
   - Create detailed issue description
   - Provide reproduction steps
   - Submit fix with tests

---

## Support & Contact

For questions or issues:
- Check this documentation first
- Review code comments
- Check GitHub issues
- Contact development team

---

## License

Viora - Content Scheduler
© 2025 All Rights Reserved

---

## Changelog

### Version 1.0.0 (Current)
- ✅ User authentication system
- ✅ Post scheduling and management
- ✅ Facebook/Instagram integration
- ✅ Calendar view
- ✅ Interactive UI with animations
- ✅ Automatic post publishing
- ✅ Manual "Post Now" functionality
- ✅ Status tracking

---

**Last Updated**: November 20, 2025
**Project Status**: Active Development
