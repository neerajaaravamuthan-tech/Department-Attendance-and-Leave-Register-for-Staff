Department Attendance and Leave Register for Staff
Project Overview

The Department Attendance and Leave Register for Staff is a web-based system developed to simplify the management of staff attendance and leave records. The system helps departments maintain accurate attendance data, monitor leave requests, and improve record-keeping efficiency.

Objectives
Automate staff attendance management.
Maintain leave records digitally.
Reduce manual paperwork.
Improve accuracy and accessibility of records.
Enhance security for staff account access.
Features
Attendance Management
Record daily staff attendance.
View attendance records.
Maintain attendance history.
Leave Management
Apply for leave.
Track leave records.
Manage leave information efficiently.
Security Enhancements
1. Secure Login Response

To prevent account enumeration attacks, the system provides the same response for both valid and invalid staff IDs during the login process.

Example Response:

If the account exists, login instructions have been sent.
2. Password Reset Module

A secure password reset mechanism has been implemented with:

One-time use reset token.
Expired token detection.
Reused token rejection.
Improved account protection.

Possible Outcomes:

Password updated successfully.
This reset link has already been used.
This reset link has expired.
Technologies Used
HTML
CSS
JavaScript
Python
CSV Dataset
Project Structure
Department-Attendance-and-Leave-Register-for-Staff
│
├── login.html
├── reset.html
├── index.html
├── style.css
├── script.js
├── prediction.py
├── attendance.csv
└── README.md
System Workflow
Staff Login
     │
     ├── Login Successful
     │         │
     │         └── Attendance Dashboard
     │
     └── Forgot Password
               │
               └── Password Reset Module
Benefits
Easy attendance tracking.
Efficient leave management.
Reduced manual errors.
Improved staff record maintenance.
Enhanced authentication security.
Better protection against unauthorized access.
Future Enhancements
Database integration.
Email-based password recovery.
Role-based access control.
Attendance analytics and reports.
Cloud deployment.
Conclusion

The Department Attendance and Leave Register for Staff provides an efficient solution for managing attendance and leave records while incorporating essential security features such as secure login responses and protected password reset functionality. The system improves administrative efficiency, data organization, and account security.


DEMO VIDEO:
https://drive.google.com/file/d/1MF9bQxXka9uJSxOdK7kdoLPuw9Dscz3Z/view?usp=sharing
