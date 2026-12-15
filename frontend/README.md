# BorrowBack Frontend

Flask now serves the team-authored HTML pages from the repository root. The
`frontend/templates/` directory contains only fallback 404 and 500 pages.

Active pages include `landdingpage.html`, `logiin.html`, `register.html`,
`dashboaard.html`, `browseitem.html`, `utemsdetail.html`, `borrowrequest.html`,
`myborrowingdetails.html`, `notifications.html`, `profile.html`, and
`trustandrelaibility.html`.

Shared CSS and JavaScript remain under `frontend/static/`. The root pages retain
their team-authored standalone markup and navigation. Their forms and static
links still need to be converted to Flask/Jinja route integrations separately.
