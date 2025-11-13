# School Management System for Odoo 17

A comprehensive school management system built for Odoo 17 that helps educational institutions manage their daily operations efficiently.

## Features

### 1. Student Management
- Complete student profile management with personal, academic, and contact information
- Parent/Guardian information tracking
- Student admission workflow (Draft → Admitted → Active → Alumni)
- Automatic admission number generation
- Photo upload support
- Track attendance percentage and academic performance
- Fee payment tracking

### 2. Teacher Management
- Comprehensive teacher profiles with professional details
- Qualification and experience tracking
- Subject and class assignments
- Employment type management (Permanent, Contract, Part-time, Visiting)
- Salary information
- Emergency contact details

### 3. Academic Year & Term Management
- Create and manage academic years
- Define academic terms/semesters
- Date validation to ensure term dates fall within academic year
- Status management (Draft, Active, Closed)

### 4. Class & Subject Management
- Class creation with division/section support
- Class capacity and available seats tracking
- Subject management with theory/practical classification
- Credit hours and marks configuration
- Teacher-subject-class assignments

### 5. Attendance Management
- Daily attendance recording
- Bulk attendance marking via Attendance Sheets
- Multiple attendance states (Present, Absent, Late, Half Day, Excused)
- Auto-load students from selected class
- Attendance percentage calculation per student
- Historical attendance records

### 6. Examination & Grading System
- Exam creation with multiple types (Unit Test, Mid Term, Final, Practical)
- Flexible marking system
- Individual grade entry for students
- Automatic percentage and grade calculation
- Grade levels: A+, A, B+, B, C+, C, F
- Pass/Fail result tracking

### 7. Report Card Generation
- Comprehensive report cards with all subjects
- Overall performance calculation
- Attendance percentage on report card
- Teacher and Principal remarks
- Professional PDF report generation
- Grading system legend

### 8. Fee Management
- Fee structure creation per class and academic year
- Multiple fee types support
- Fee payment tracking with multiple payment methods
- Payment status automation (Draft, Pending, Partial, Paid, Overdue)
- Fee collection wizard for easy payment recording
- Outstanding fee reports

### 9. Security & Access Control
- Role-based access control
  - User (Read-only access)
  - Teacher (Can update students, attendance, and grades)
  - Principal (Extended access)
  - Manager (Full access)
- Record rules for data security
- Multi-company support

### 10. Reporting
- Student information reports
- Report cards with professional formatting
- PDF export functionality

## Installation

1. Copy the `om_school_management` folder to your Odoo addons directory
2. Update the apps list in Odoo
3. Search for "School Management System"
4. Click Install

## Configuration

### Initial Setup
1. Go to School Management → Configuration
2. Create Academic Years
3. Create Academic Terms (if needed)
4. Define Fee Types (Tuition, Transport, Library, etc.)
5. Create Classes
6. Create Subjects
7. Assign Subjects to Classes

### User Setup
1. Go to Settings → Users & Companies → Users
2. Assign appropriate School Management roles to users:
   - School Manager: Full access
   - School Principal: Can manage academics and reports
   - School Teacher: Can manage attendance and grades
   - School User: Read-only access

## Usage Guide

### Student Enrollment
1. Navigate to Students → Students
2. Click Create
3. Fill in student details
4. Click "Admit" to approve admission
5. Click "Activate" to make the student active

### Marking Attendance
1. Go to Attendance → Attendance Sheets
2. Click Create
3. Select Date, Class, and Academic Year
4. Click "Load Students"
5. Mark attendance status for each student
6. Click "Confirm Attendance"

### Recording Exam Grades
1. Create an Exam (Examinations → Examinations)
2. Enter exam details and click "Schedule"
3. After exam completion, click "Mark as Completed"
4. Go to Examinations → Grades
5. Create grade records for each student
6. Enter marks obtained

### Generating Report Cards
1. Go to Examinations → Report Cards
2. Click Create
3. Select Student, Academic Year, and Term
4. Add grades from completed exams
5. Add teacher and principal remarks
6. Click "Publish"
7. Print report card

### Fee Management
1. Create Fee Structure (Fee Management → Fee Structures)
2. Define fee lines with amounts
3. Click "Activate"
4. Create Fee Payments for students
5. Use "Make Payment" button to record payments

## Technical Details

### Models
- `school.academic.year` - Academic Year
- `school.academic.term` - Academic Terms
- `school.student` - Student Management
- `school.teacher` - Teacher Management
- `school.class` - Class Management
- `school.subject` - Subject Management
- `school.attendance` - Attendance Records
- `school.attendance.sheet` - Bulk Attendance
- `school.exam` - Examination Management
- `school.grade` - Student Grades
- `school.report.card` - Report Cards
- `school.fee.structure` - Fee Structure
- `school.fee.type` - Fee Types
- `school.fee.payment` - Fee Payments

### Dependencies
- base
- mail
- contacts
- account

## Support & Customization

For customization requests or support, please contact your Odoo implementation partner.

## Version
- Module Version: 17.0.1.0.0
- Odoo Version: 17.0
- License: LGPL-3

## Author
Your Company

## Changelog

### Version 17.0.1.0.0
- Initial release
- Complete student and teacher management
- Attendance tracking system
- Examination and grading system
- Fee management system
- Report generation
