# BorrowBack Frontend

Clean, responsive HTML5 + CSS3 + Vanilla JS frontend prepared for Flask/Jinja backend integration.
All pages open directly as a static frontend preview and contain no backend logic or `localStorage` state.

## Folder Structure

```text
frontend/
├── templates/
│   ├── base.html              # Reference Jinja2 base layout ({% block content %})
│   ├── index.html             # Landing page
│   ├── login.html             # Student login
│   ├── register.html          # Student registration
│   ├── dashboard.html         # User dashboard
│   ├── explore.html           # Explore / search items
│   ├── item-details.html      # Item details & borrow request modal
│   ├── add-item.html          # Add / lend an item
│   ├── edit-item.html         # Edit listed item
│   ├── requests.html          # Incoming & outgoing borrow requests
│   ├── borrowing-history.html # Past & completed borrowings
│   ├── notifications.html     # User notifications
│   ├── profile.html           # User profile
│   └── reviews.html           # Ratings & reviews
├── static/
│   ├── css/
│   │   ├── style.css          # Core design system & components
│   │   └── responsive.css     # Tablet & mobile breakpoints
│   ├── js/
│   │   └── app.js             # Mobile nav toggle, modal helpers, preview form guard
│   └── images/                # Place item/campus images here
└── README.md
```

## Backend Integration Points (Flask / Jinja2)

1. **Template Inheritance**: Switch standalone `<head>`/`<header>`/`<footer>` in each template to `{% extends "base.html" %}` when serving via Flask `render_template()`.
2. **Authentication**:
   - `login.html` → `POST /login`
   - `register.html` → `POST /register`
3. **Items**:
   - `explore.html` → `GET /explore?q=...&category=...` (`{% for item in items %}`)
   - `item-details.html` → `GET /items/<id>` and `POST /items/<id>/request`
   - `add-item.html` → `POST /items/add` (`enctype="multipart/form-data"`)
   - `edit-item.html` → `POST /items/<id>/edit`
4. **Dashboard, Requests & History**:
   - `dashboard.html` → `{{ user.name }}`, `{{ stats.* }}`
   - `requests.html` → `incoming_requests`, `outgoing_requests`, approve/decline `POST` routes
   - `borrowing-history.html` → `{% for record in history %}`
   - `notifications.html` → `{% for n in notifications %}`
   - `profile.html` & `reviews.html` → `{{ user.* }}`, `POST /reviews/add`, `{% for review in reviews %}`
