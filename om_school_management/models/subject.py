from odoo import models, fields, api


class Subject(models.Model):
    _name = 'school.subject'
    _description = 'School Subject'
    _order = 'name'

    name = fields.Char(string='Subject Name', required=True)
    code = fields.Char(string='Subject Code', required=True)
    description = fields.Text(string='Description')

    # Subject Details
    subject_type = fields.Selection([
        ('theory', 'Theory'),
        ('practical', 'Practical'),
        ('both', 'Theory & Practical')
    ], string='Subject Type', default='theory', required=True)

    credit_hours = fields.Integer(string='Credit Hours')
    max_marks = fields.Integer(string='Maximum Marks', default=100)
    min_marks = fields.Integer(string='Minimum Passing Marks', default=40)

    # Relations
    teacher_ids = fields.Many2many('school.teacher', string='Teachers')
    class_ids = fields.Many2many('school.class', string='Classes')

    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text(string='Notes')

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Subject Code must be unique!'),
    ]

    def name_get(self):
        result = []
        for record in self:
            name = f"{record.name} ({record.code})"
            result.append((record.id, name))
        return result
