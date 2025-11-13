from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Attendance(models.Model):
    _name = 'school.attendance'
    _description = 'Student Attendance'
    _order = 'date desc, student_id'

    student_id = fields.Many2one('school.student', string='Student', required=True, ondelete='cascade')
    class_id = fields.Many2one('school.class', string='Class', required=True)
    date = fields.Date(string='Date', required=True, default=fields.Date.today)
    state = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('half_day', 'Half Day'),
        ('excused', 'Excused')
    ], string='Attendance Status', default='present', required=True)

    remarks = fields.Text(string='Remarks')
    teacher_id = fields.Many2one('school.teacher', string='Marked By')
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    _sql_constraints = [
        ('unique_attendance', 'unique(student_id, date)', 'Attendance for this student on this date already exists!'),
    ]

    @api.constrains('date', 'academic_year_id')
    def _check_date(self):
        for record in self:
            if record.academic_year_id:
                if record.date < record.academic_year_id.date_start or record.date > record.academic_year_id.date_end:
                    raise ValidationError('Attendance date must be within the Academic Year!')

    def action_mark_present(self):
        self.state = 'present'

    def action_mark_absent(self):
        self.state = 'absent'

    def action_mark_late(self):
        self.state = 'late'


class AttendanceSheet(models.Model):
    _name = 'school.attendance.sheet'
    _description = 'Attendance Sheet'
    _order = 'date desc'

    name = fields.Char(string='Sheet Name', compute='_compute_name', store=True)
    date = fields.Date(string='Date', required=True, default=fields.Date.today)
    class_id = fields.Many2one('school.class', string='Class', required=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)
    teacher_id = fields.Many2one('school.teacher', string='Marked By')

    attendance_line_ids = fields.One2many('school.attendance.sheet.line', 'sheet_id', string='Attendance Lines')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed')
    ], string='Status', default='draft', required=True)

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    @api.depends('date', 'class_id')
    def _compute_name(self):
        for record in self:
            if record.date and record.class_id:
                record.name = f"Attendance - {record.class_id.name} - {record.date}"
            else:
                record.name = "New Attendance Sheet"

    def action_load_students(self):
        """Load all students from the selected class"""
        self.attendance_line_ids.unlink()
        if self.class_id:
            students = self.env['school.student'].search([
                ('class_id', '=', self.class_id.id),
                ('state', 'in', ['admitted', 'active'])
            ])
            lines = []
            for student in students:
                lines.append((0, 0, {
                    'student_id': student.id,
                    'state': 'present'
                }))
            self.attendance_line_ids = lines

    def action_confirm(self):
        """Confirm attendance and create individual attendance records"""
        for line in self.attendance_line_ids:
            # Check if attendance already exists
            existing = self.env['school.attendance'].search([
                ('student_id', '=', line.student_id.id),
                ('date', '=', self.date)
            ])
            if existing:
                existing.write({
                    'state': line.state,
                    'remarks': line.remarks,
                    'teacher_id': self.teacher_id.id,
                })
            else:
                self.env['school.attendance'].create({
                    'student_id': line.student_id.id,
                    'class_id': self.class_id.id,
                    'date': self.date,
                    'state': line.state,
                    'remarks': line.remarks,
                    'teacher_id': self.teacher_id.id,
                    'academic_year_id': self.academic_year_id.id,
                })
        self.state = 'confirmed'

    def action_set_draft(self):
        self.state = 'draft'


class AttendanceSheetLine(models.Model):
    _name = 'school.attendance.sheet.line'
    _description = 'Attendance Sheet Line'

    sheet_id = fields.Many2one('school.attendance.sheet', string='Attendance Sheet', required=True, ondelete='cascade')
    student_id = fields.Many2one('school.student', string='Student', required=True)
    state = fields.Selection([
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('half_day', 'Half Day'),
        ('excused', 'Excused')
    ], string='Attendance Status', default='present', required=True)
    remarks = fields.Text(string='Remarks')
