# MiniSocial – Mini Social Media Platform (CodeAlpha Task 2)

A clean, modern, and responsive mini social media web application built using **Django** as part of the **CodeAlpha Full Stack Web Development Internship**.

---

## Features

- **User Authentication:** Secure user registration, login, and logout system.
- **Create & Share Posts:** Users can create posts with captions and optional image URLs.
- **Interactive Feed:** Chronological feed displaying all posts with modern UI styling, circular user avatars, and responsive cards.
- **Like System:** Users can like and unlike posts with live like counts.
- **Comment System:** Users can add and view comments on any post directly from the feed.
- **User Profiles & Follow System:** Dedicated profile pages displaying user posts, follower/following counts, and a Follow/Unfollow toggle.

---

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML5, CSS3 (Custom modern responsive UI with Poppins font)
- **Database:** SQLite3

---

## Project Structure

```text
social_media/
├── config/               # Django project settings and root URLs
├── core/                 # Main app (models, views, URLs, templates)
│   └── templates/core/   # HTML templates (base, feed, profile, login, register, create_post)
├── manage.py
├── requirements.txt
└── README.md