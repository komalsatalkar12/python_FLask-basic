# Part-5 Quick Reference Guide

## Website Navigation Structure

```
┌─────────────────────────────────────────────┐
│  Navbar: Komal Satalkar                    │
│  [Home] [About] [Projects] [Blog] [Contact]│
└─────────────────────────────────────────────┘
         ↓
    ┌────────────┴────────────┬──────────────┬────────────┬──────────┐
    ↓                         ↓              ↓            ↓          ↓
  [Home]                    [About]       [Projects]   [Blog]    [Contact]
   - Hero                   - Bio         - Grid       - Posts    - Email
   - Name                   - Skills      - Cards      - Dates    - Phone
   - Title                  - Learning    - Status     - Content  - GitHub
   - Bio                    - Goals       - Links                 - LinkedIn
   - Latest Post                           ↓
   - Buttons                          [Project Detail]
   - Quick Links                      - Full Details
                                      - Tech Stack
                                      - Status
                                      - Navigation
```

---

## Pages & Content

### 1. Home Page (`/`)
**Content:**
- Welcome message with user name
- Job title
- Bio/About section
- Latest blog post (if any)
- Buttons to Projects and Contact pages

### 2. About Page (`/about`)
**Content:**
- Full biography
- Technical skills (displayed as tags)
- Learning goals
- What the user is currently learning

### 3. Projects Page (`/projects`)
**Content:**
- Grid of all projects
- Project cards showing:
  - Project name
  - Description
  - Technologies used (tech tags)
  - Project status (Completed/In Progress/Planned)
  - "View Details" button
- Project statistics

### 4. Blog Page (`/blog`)
**Content:**
- List of blog posts
- Each post shows:
  - Title
  - Date
  - Content

### 5. Contact Page (`/contact`)
**Content:**
- Call to action
- Contact information:
  - Email (clickable mailto link)
  - Phone number
  - GitHub profile link (external)
  - LinkedIn profile link (external)
- Congratulations message
- Quick navigation links

### 6. Individual Project Page (`/project/<id>`)
**Content:**
- Full project name
- Status badge
- Complete description
- Technologies used
- Skills required
- Navigation to previous/next projects

---

## Data Available on Each Page

### PERSONAL_INFO (all pages)
```python
{
    "name": "Komal Satalkar",
    "title": "Frontend & Python Flask Developer",
    "bio": "Passionate frontend developer...",
    "about": "I am a Frontend & Python Flask Developer",
    "email": "komal@example.com",
    "phone": "9999999999",
    "github": "https://github.com/yourusername",
    "linkedin": "https://linkedin.com/in/yourusername",
    "skills": ["HTML", "CSS", "JavaScript", "Python", "Flask"],
    "projects": [...]
}
```

### PROJECTS Data
Each project includes:
- `id`: Project identifier
- `name`: Project name
- `description`: What the project does
- `tech`: Technologies used (list)
- `skills`: Skills demonstrated
- `status`: Current status (Completed/In Progress/Planned)

### BLOG_POSTS Data
Each post includes:
- `title`: Post title
- `content`: Post content
- `date`: Publication date

---

## All Routes in the App

| Route | Page | Purpose |
|-------|------|---------|
| `/` | Home | Landing page with latest post |
| `/about` | About | User bio and skills |
| `/projects` | Projects | All projects grid view |
| `/project/<id>` | Project Detail | Single project full details |
| `/blog` | Blog | All blog posts |
| `/contact` | Contact | Contact information |
| `/skill/<name>` | Projects by Skill | Filter projects by technology |

---

## How to Customize

### Change Personal Information
Edit `app.py`:
```python
PERSONAL_INFO = {
    "name": "Your Name",
    "title": "Your Title",
    "email": "your@email.com",
    # ... other fields
}
```

### Add New Project
Add to `PROJECTS` list in `app.py`:
```python
{
    "id": 4,
    "name": "Your Project Name",
    "description": "What it does",
    "tech": ["Technology1", "Technology2"],
    "skills": ["Skill1", "Skill2"],
    "status": "Completed"
}
```

### Add Blog Post
Add to `BLOG_POSTS` in `app.py`:
```python
{
    "title": "Post Title",
    "content": "Post content here",
    "date": "2026-01-08"
}
```

---

## Styling

All pages use:
- **Color scheme**: Purple gradient (#667eea to #764ba2)
- **Fonts**: Segoe UI, Tahoma, Arial
- **Layout**: Responsive grid for projects
- **Interactive**: Hover effects on cards and buttons
- **Icons/Badges**: Status badges for projects, tech tags

The styling is defined in `static/style.css`.

---

## Testing the Site

1. **Start the server:**
   ```bash
   .\.venv\Scripts\python part-5\app.py
   ```

2. **Open browser:**
   ```
   http://localhost:5000
   ```

3. **Click through all pages:**
   - Check navbar appears on every page
   - Verify all links work
   - Ensure all content displays correctly
   - Test responsive design (resize browser)

4. **Stop server:**
   Press `CTRL+C` in the terminal

---

## Files Structure

```
part-5/
├── app.py                    # Main Flask application (routes & data)
├── templates/
│   ├── base.html            # Base template (navbar, footer)
│   ├── index.html           # Home page
│   ├── about.html           # About page
│   ├── projects.html        # Projects list
│   ├── project_detail.html  # Single project view
│   ├── blog.html            # Blog posts
│   └── contact.html         # Contact information
└── static/
    └── style.css            # All CSS styling
```

---

## Flask Concepts Used

1. **Routing** (`@app.route`) - Multiple pages
2. **Template Inheritance** (`extends base.html`) - Consistent layout
3. **Jinja2 Variables** (`{{ variable }}`) - Display data
4. **Jinja2 Loops** (`{% for %}`) - Display collections
5. **Jinja2 Conditionals** (`{% if %}`) - Show/hide content
6. **Static Files** (`url_for('static')`) - CSS and images
7. **Dynamic Routes** (`/project/<int:id>`) - Individual pages

---

**Status:** ✅ All pages working • ✅ Navigation complete • ✅ All content displays
