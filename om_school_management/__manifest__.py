{
    'name': 'School Management System',
    'version': '17.0.1.0.0',
    'category': 'Education',
    'summary': 'Complete School Management System for Odoo 17',
    'description': """
        School Management System
        ========================
        * Student Management
        * Teacher Management
        * Class & Subject Management
        * Attendance Tracking
        * Examination & Grading System
        * Fee Management
        * Academic Year Management
        * Student Performance Reports
        * Parent Portal Integration
    """,
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'mail', 'contacts', 'account'],
    'data': [
        # Security
        'security/school_security.xml',
        'security/ir.model.access.csv',

        # Data
        'data/sequence.xml',

        # Views
        'views/academic_year_views.xml',
        'views/student_views.xml',
        'views/teacher_views.xml',
        'views/class_views.xml',
        'views/subject_views.xml',
        'views/attendance_views.xml',
        'views/exam_views.xml',
        'views/grade_views.xml',
        'views/fee_views.xml',
        'views/menu.xml',

        # Reports
        'report/student_report.xml',
        'report/student_report_template.xml',
        'report/report_card_template.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
