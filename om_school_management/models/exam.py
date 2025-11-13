from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Exam(models.Model):
    _name = 'school.exam'
    _description = 'Examination'
    _order = 'exam_date desc'

    name = fields.Char(string='Exam Name', required=True)
    code = fields.Char(string='Exam Code', required=True)
    exam_type = fields.Selection([
        ('unit_test', 'Unit Test'),
        ('mid_term', 'Mid Term'),
        ('final', 'Final Exam'),
        ('practical', 'Practical'),
        ('other', 'Other')
    ], string='Exam Type', required=True, default='unit_test')

    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)
    academic_term_id = fields.Many2one('school.academic.term', string='Academic Term')
    class_id = fields.Many2one('school.class', string='Class', required=True)
    subject_id = fields.Many2one('school.subject', string='Subject', required=True)

    exam_date = fields.Date(string='Exam Date', required=True)
    exam_time = fields.Float(string='Exam Time (Hours)')
    total_marks = fields.Integer(string='Total Marks', required=True, default=100)
    passing_marks = fields.Integer(string='Passing Marks', required=True, default=40)

    teacher_id = fields.Many2one('school.teacher', string='Examiner')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True)

    # Relations
    grade_ids = fields.One2many('school.grade', 'exam_id', string='Grades')

    description = fields.Text(string='Description')
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    @api.constrains('passing_marks', 'total_marks')
    def _check_marks(self):
        for record in self:
            if record.passing_marks > record.total_marks:
                raise ValidationError('Passing marks cannot be greater than total marks!')

    def action_schedule(self):
        self.state = 'scheduled'

    def action_complete(self):
        self.state = 'completed'

    def action_cancel(self):
        self.state = 'cancelled'

    def action_set_draft(self):
        self.state = 'draft'
