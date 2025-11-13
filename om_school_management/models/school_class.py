from odoo import models, fields, api


class SchoolClass(models.Model):
    _name = 'school.class'
    _description = 'School Class'
    _order = 'sequence, name'

    name = fields.Char(string='Class Name', required=True)
    code = fields.Char(string='Class Code', required=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)
    teacher_id = fields.Many2one('school.teacher', string='Class Teacher')
    division = fields.Char(string='Division/Section')
    capacity = fields.Integer(string='Maximum Capacity', default=40)
    sequence = fields.Integer(string='Sequence', default=10)

    # Relations
    student_ids = fields.One2many('school.student', 'class_id', string='Students')
    subject_ids = fields.Many2many('school.subject', string='Subjects')

    # Computed Fields
    student_count = fields.Integer(string='Number of Students', compute='_compute_student_count', store=True)
    available_seats = fields.Integer(string='Available Seats', compute='_compute_available_seats', store=True)

    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text(string='Notes')

    _sql_constraints = [
        ('code_unique', 'unique(code, academic_year_id)', 'Class Code must be unique per Academic Year!'),
    ]

    @api.depends('student_ids')
    def _compute_student_count(self):
        for record in self:
            record.student_count = len(record.student_ids.filtered(lambda s: s.state in ['admitted', 'active']))

    @api.depends('capacity', 'student_count')
    def _compute_available_seats(self):
        for record in self:
            record.available_seats = record.capacity - record.student_count

    def name_get(self):
        result = []
        for record in self:
            name = f"{record.name}"
            if record.division:
                name += f" - {record.division}"
            result.append((record.id, name))
        return result
