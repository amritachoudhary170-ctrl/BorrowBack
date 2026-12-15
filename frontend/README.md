# BorrowBack Frontend

> **Status:** Static frontend UI only. **This frontend is not connected to a backend yet.** All forms, filters, modals, and notifications are static UI previews with `BACKEND TODO:` markers for future Flask/Jinja integration.

## Folder Structure

```text
frontend/
├── templates/
│   ├── base.html              # Reference Jinja2 base layout ({% block content %})
│   ├── index.html             # Landing / home page
│   ├── login.html             # Student login
│   ├── register.html          # Student registration
│   ├── dashboard.html         # User dashboard
│   ├── explore.html           # Explore / search & filter items
│   ├── item-details.html      # Item details & borrow request modal
│   ├── add-item.html          # Add / lend an item (with image preview)
│   ├── edit-item.html         # Edit listed item (with image preview)
│   ├── requests.html          # Incoming & outgoing requests + empty state tab
│   ├── borrowing-history.html # Borrowing history & return confirmation modal
│   ├── notifications.html     # Dismissible notifications & empty state
│   ├── profile.html           # User profile & profile editing form
│   ├── reviews.html           # Ratings & reviews submission
│   ├── 404.html               # Not Found error page
│   └── 500.html               # Server Error page
├── static/
│   ├── css/
│   │   ├── style.css          # Warm Campus Commons design system & UI states
│   │   └── responsive.css     # Tablet (<= 960px) & mobile (<= 768px) breakpoints
│   ├── js/
│   │   └── app.js             # UI-only JS (nav, modals, Escape key, toggles, previews)
│   └── images/                # Static image assets directory
└── README.md
```

## Static Preview Instructions

1. Open `frontend/templates/index.html` directly in any modern browser, **or**
2. Serve locally with a static file server (e.g. `python3 -m http.server 8000` from the `frontend/` folder) and visit `http://localhost:8000/templates/index.html`.

## Responsive Design Notes

- `style.css` sets `overflow-x: hidden` and fluid `.container` / `.grid` layouts to prevent horizontal scrolling on mobile (`375px+`).
- `responsive.css` collapses 3- and 4-column grids at `<= 960px` and switches to a single-column layout with a collapsible mobile navigation drawer at `<= 768px`.

## Backend Integration Points

Search for `BACKEND TODO:` across `frontend/templates/` to wire up:
- **Auth**: `POST /login`, `POST /register`, CSRF tokens, Flask sessions.
- **Items**: `GET /explore`, `GET /items/<id>`, `POST /items/add`, `POST /items/<id>/edit`.
- **Borrowing & Returns**: `POST /items/<id>/request`, `POST /requests/<id>/decision`, `POST /borrowing/<id>/return`.
- **Profile, Reviews & Notifications**: `POST /profile/edit`, `POST /reviews/add`, `GET /notifications`, `POST /notifications/<id>/read`.
