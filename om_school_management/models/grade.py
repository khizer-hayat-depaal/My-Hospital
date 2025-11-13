from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Grade(models.Model):
    _name = 'school.grade'
    _description = 'Student Grade'
    _order = 'exam_id desc, student_id'

    student_id = fields.Many2one('school.student', string='Student', required=True, ondelete='cascade')
    exam_id = fields.Many2one('school.exam', string='Exam', required=True, ondelete='cascade')
    subject_id = fields.Many2one(related='exam_id.subject_id', string='Subject', store=True, readonly=True)
    class_id = fields.Many2one(related='exam_id.class_id', string='Class', store=True, readonly=True)

    marks_obtained = fields.Float(string='Marks Obtained', required=True)
    total_marks = fields.Integer(related='exam_id.total_marks', string='Total Marks', readonly=True)
    passing_marks = fields.Integer(related='exam_id.passing_marks', string='Passing Marks', readonly=True)

    percentage = fields.Float(string='Percentage', compute='_compute_percentage', store=True)
    grade = fields.Char(string='Grade', compute='_compute_grade', store=True)
    result = fields.Selection([
        ('pass', 'Pass'),
        ('fail', 'Fail'),
        ('absent', 'Absent')
    ], string='Result', compute='_compute_result', store=True)

    remarks = fields.Text(string='Remarks')
    teacher_id = fields.Many2one('school.teacher', string='Graded By')

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    _sql_constraints = [
        ('unique_grade', 'unique(student_id, exam_id)', 'Grade for this student and exam already exists!'),
    ]

    @api.constrains('marks_obtained', 'total_marks')
    def _check_marks(self):
        for record in self:
            if record.marks_obtained > record.total_marks:
                raise ValidationError('Marks obtained cannot be greater than total marks!')
            if record.marks_obtained < 0:
                raise ValidationError('Marks obtained cannot be negative!')

    @api.depends('marks_obtained', 'total_marks')
    def _compute_percentage(self):
        for record in self:
            if record.total_marks > 0:
                record.percentage = (record.marks_obtained / record.total_marks) * 100
            else:
                record.percentage = 0.0

    @api.depends('percentage')
    def _compute_grade(self):
        for record in self:
            if record.percentage >= 90:
                record.grade = 'A+'
            elif record.percentage >= 80:
                record.grade = 'A'
            elif record.percentage >= 70:
                record.grade = 'B+'
            elif record.percentage >= 60:
                record.grade = 'B'
            elif record.percentage >= 50:
                record.grade = 'C+'
            elif record.percentage >= 40:
                record.grade = 'C'
            else:
                record.grade = 'F'

    @api.depends('marks_obtained', 'passing_marks')
    def _compute_result(self):
        for record in self:
            if record.marks_obtained >= record.passing_marks:
                record.result = 'pass'
            elif record.marks_obtained == 0:
                record.result = 'absent'
            else:
                record.result = 'fail'


class ReportCard(models.Model):
    _name = 'school.report.card'
    _description = 'Student Report Card'
    _order = 'academic_year_id desc, student_id'

    name = fields.Char(string='Report Card', compute='_compute_name', store=True)
    student_id = fields.Many2one('school.student', string='Student', required=True, ondelete='cascade')
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)
    academic_term_id = fields.Many2one('school.academic.term', string='Academic Term')
    class_id = fields.Many2one('school.class', string='Class', required=True)

    grade_ids = fields.Many2many('school.grade', string='Grades')

    total_marks = fields.Float(string='Total Marks', compute='_compute_totals', store=True)
    marks_obtained = fields.Float(string='Marks Obtained', compute='_compute_totals', store=True)
    percentage = fields.Float(string='Percentage', compute='_compute_totals', store=True)
    overall_grade = fields.Char(string='Overall Grade', compute='_compute_overall_grade', store=True)
    overall_result = fields.Selection([
        ('pass', 'Pass'),
        ('fail', 'Fail')
    ], string='Overall Result', compute='_compute_overall_result', store=True)

    attendance_percentage = fields.Float(string='Attendance %', compute='_compute_attendance', store=True)

    teacher_remarks = fields.Text(string='Teacher Remarks')
    principal_remarks = fields.Text(string='Principal Remarks')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('published', 'Published')
    ], string='Status', default='draft', required=True)

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    @api.depends('student_id', 'academic_year_id', 'academic_term_id')
    def _compute_name(self):
        for record in self:
            name_parts = [record.student_id.name if record.student_id else '']
            if record.academic_year_id:
                name_parts.append(record.academic_year_id.name)
            if record.academic_term_id:
                name_parts.append(record.academic_term_id.name)
            record.name = ' - '.join(filter(None, name_parts)) or 'New Report Card'

    @api.depends('grade_ids', 'grade_ids.marks_obtained', 'grade_ids.total_marks')
    def _compute_totals(self):
        for record in self:
            if record.grade_ids:
                record.total_marks = sum(record.grade_ids.mapped('total_marks'))
                record.marks_obtained = sum(record.grade_ids.mapped('marks_obtained'))
                if record.total_marks > 0:
                    record.percentage = (record.marks_obtained / record.total_marks) * 100
                else:
                    record.percentage = 0.0
            else:
                record.total_marks = 0.0
                record.marks_obtained = 0.0
                record.percentage = 0.0

    @api.depends('percentage')
    def _compute_overall_grade(self):
        for record in self:
            if record.percentage >= 90:
                record.overall_grade = 'A+'
            elif record.percentage >= 80:
                record.overall_grade = 'A'
            elif record.percentage >= 70:
                record.overall_grade = 'B+'
            elif record.percentage >= 60:
                record.overall_grade = 'B'
            elif record.percentage >= 50:
                record.overall_grade = 'C+'
            elif record.percentage >= 40:
                record.overall_grade = 'C'
            else:
                record.overall_grade = 'F'

    @api.depends('grade_ids', 'grade_ids.result')
    def _compute_overall_result(self):
        for record in self:
            if record.grade_ids:
                if any(grade.result == 'fail' for grade in record.grade_ids):
                    record.overall_result = 'fail'
                else:
                    record.overall_result = 'pass'
            else:
                record.overall_result = False

    @api.depends('student_id', 'academic_year_id')
    def _compute_attendance(self):
        for record in self:
            if record.student_id and record.academic_year_id:
                attendances = self.env['school.attendance'].search([
                    ('student_id', '=', record.student_id.id),
                    ('academic_year_id', '=', record.academic_year_id.id)
                ])
                total = len(attendances)
                if total > 0:
                    present = len(attendances.filtered(lambda x: x.state == 'present'))
                    record.attendance_percentage = (present / total) * 100
                else:
                    record.attendance_percentage = 0.0
            else:
                record.attendance_percentage = 0.0

    def action_publish(self):
        self.state = 'published'

    def action_set_draft(self):
        self.state = 'draft'
