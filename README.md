# 💼 MicroJobs: Micro-Task Marketplace

MicroJobs is a Flask web app where students and freelancers find small paid tasks, and people who need quick help post them. We built it as our 3rd-semester Full Stack Development (FSD-1) group project at L.J. Institute of Engineering and Technology, Ahmedabad.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952B3?logo=bootstrap&logoColor=white)

![Browse jobs page](docs/screenshots/browse-jobs.png)

## ✨ Features

- **Two roles:** sign up as a Job Worker (to earn) or a Job Creator (to post jobs)
- **Accounts:** registration with hashed passwords (Werkzeug), login sessions and logout
- **Post a job:** title, description, budget in ₹, category and deadline. Only logged-in users can post
- **Browse jobs:** the 20 newest jobs, shown as cards with budget and category
- **Profile dashboard:** jobs applied and completed, plus jobs posted, with status badges (Completed, In Progress, Active, Closed)
- **Responsive UI** built with Bootstrap 5

> The profile dashboard currently shows sample data, and the search and filter bar on the Browse Jobs page is not yet connected to the backend.

## 🙋 My contribution

I built the user profile dashboard, including job-status tracking for jobs applied to and jobs posted.

## 📸 Screenshots

| Home | Post a job |
|---|---|
| ![Home page](docs/screenshots/home.png) | ![Post a job page](docs/screenshots/post-job.png) |
| **Profile dashboard** | **Register** |
| ![Profile dashboard](docs/screenshots/profile.png) | ![Register page](docs/screenshots/register.png) |

*The screenshots show the app's real templates rendered with sample data.*

## 🛠️ Tech stack

- **Backend:** Python, Flask, Werkzeug security
- **Database:** MySQL through `mysql-connector-python`
- **Frontend:** Jinja2 templates, Bootstrap 5, JavaScript

## 🗄️ Database

`schema.sql` creates the two tables the app uses. It was reconstructed from the SQL queries in `app.py`.

| Table | Columns |
|---|---|
| `users` | `user_id`, `name`, `email`, `password_hash`, `role`, `created_at` |
| `jobs` | `job_id`, `client_id` (references `users`), `title`, `description`, `budget`, `category`, `deadline`, `created_at` |

## ▶️ Run locally

1. Install Python 3 and MySQL 8.
2. Create the database and tables:

   ```bash
   mysql -u root -p < schema.sql
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Set your MySQL username and password in `db_config` in `app.py`.
5. Start the app and open http://127.0.0.1:5000:

   ```bash
   python app.py
   ```

## 📁 Project structure

```text
MicroJobs/
├── app.py              # Flask routes, authentication and database access
├── schema.sql          # MySQL tables
├── requirements.txt
├── templates/          # home, browse jobs, post job, profile, login, register
├── static/             # CSS and JavaScript
├── prototypes/         # static HTML mockups of an upgraded UI
└── docs/screenshots/
```

## 👥 Team

A group project for FSD-1 (3rd semester) at L.J. Institute of Engineering and Technology, Ahmedabad. The code was first shared in [hetbharodiya/FSD_1](https://github.com/hetbharodiya/FSD_1) by teammate [@hetbharodiya](https://github.com/hetbharodiya).
