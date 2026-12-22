# CampusSync

**Smart Campus Management System**

CampusSync is a Django-based campus management platform for Vemu Institute of Technology's EEE Department. Local development uses SQLite; Vercel deployments use TiDB Cloud.

## Included scope
- Multiple Admins
- Student self-registration + Admin approval + roll-number verification
- Faculty self-registration + Admin approval
- Student and Faculty profiles with photos
- 1st/2nd/3rd/4th year, no sections
- Subjects and faculty assignment
- Period-wise, subject-wise attendance
- Admin attendance editing
- Marks: Mid-1, Mid-2, Assignment, Lab, Semester
- Assignments with fixed deadlines and PDF submissions
- Faculty can directly add a student's assignment PDF
- Library: book name/author, issue, return, due/overdue
- Timetable data + timetable image/PDF upload
- Functions/Seminars: date, time, venue, details, photos, posters, certificates
- Event photo upload restricted to Admin/Faculty
- Global search foundation
- Excel report foundation
- Moderate responsive CSS
- In-app notifications; automated email notifications are not configured

## Local development
1. Create and activate a virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env`. For local MySQL, set `DB_HOST=127.0.0.1` and `DB_PORT=3306`; loopback hosts use Django's MySQL backend. Remove or comment out `DB_HOST` to use SQLite, or set the TiDB Cloud connection variables for a remote TiDB database. Set a local `SECRET_KEY`.
4. Run `python manage.py migrate`, then `python manage.py createsuperuser`.
5. Start the server with `python manage.py runserver`.

## Deploy to Vercel
Set these variables in the Vercel project settings:
- `SECRET_KEY`: a unique, randomly generated secret.
- `DEBUG`: `False`.
- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`: TiDB Cloud connection details.
- `ALLOWED_HOSTS`: `.vercel.app,localhost,127.0.0.1` (add any custom domains).

The Vercel static build collects static files, and WhiteNoise serves them from the Python function. Apply database migrations before using the deployment:

```powershell
$env:DB_HOST = "your-tidb-hostname"
$env:DB_PORT = "4000"
$env:DB_NAME = "your-database-name"
$env:DB_USER = "your-tidb-username"
$env:DB_PASSWORD = "your-tidb-password"
python manage.py migrate
```

Uploaded media files need persistent external storage; files written to a Vercel function's local filesystem are not durable.
