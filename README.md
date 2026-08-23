# VemuEEE

Django + MySQL Student Academic Management System for Vemu Institute of Technology, Department of EEE.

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
- Notifications/email intentionally excluded

## Setup in PyCharm
1. Extract this ZIP.
2. Open the extracted `VemuEEE` folder in PyCharm.
3. Create/activate a virtual environment.
4. Run `pip install -r requirements.txt`.
5. Create MySQL database `vemueee`.
6. Copy `.env.example` to `.env` and enter MySQL credentials.
7. Run:
   python manage.py makemigrations
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver

The project is a runnable foundation. Domain modules are scaffolded for incremental implementation.
