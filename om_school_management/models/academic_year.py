from odoo import models, fields, api
from odoo.exceptions import ValidationError


class AcademicYear(models.Model):
    _name = 'school.academic.year'
    _description = 'Academic Year'
    _order = 'date_start desc'

    name = fields.Char(string='Academic Year', required=True)
    code = fields.Char(string='Code', required=True)
    date_start = fields.Date(string='Start Date', required=True)
    date_end = fields.Date(string='End Date', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('closed', 'Closed')
    ], string='Status', default='draft', required=True)
    description = fields.Text(string='Description')
    sequence = fields.Integer(string='Sequence', default=10)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Academic Year Code must be unique!'),
    ]

    @api.constrains('date_start', 'date_end')
    def _check_dates(self):
        for record in self:
            if record.date_start >= record.date_end:
                raise ValidationError('End Date must be greater than Start Date!')

    def action_set_active(self):
        # Set all other academic years to draft
        self.search([('id', '!=', self.id), ('state', '=', 'active')]).write({'state': 'draft'})
        self.state = 'active'

    def action_set_closed(self):
        self.state = 'closed'

    def action_set_draft(self):
        self.state = 'draft'


class AcademicTerm(models.Model):
    _name = 'school.academic.term'
    _description = 'Academic Term/Semester'
    _order = 'date_start desc'

    name = fields.Char(string='Term Name', required=True)
    code = fields.Char(string='Code', required=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True, ondelete='cascade')
    date_start = fields.Date(string='Start Date', required=True)
    date_end = fields.Date(string='End Date', required=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('closed', 'Closed')
    ], string='Status', default='draft', required=True)
    description = fields.Text(string='Description')

    @api.constrains('date_start', 'date_end', 'academic_year_id')
    def _check_dates(self):
        for record in self:
            if record.date_start >= record.date_end:
                raise ValidationError('End Date must be greater than Start Date!')
            if record.date_start < record.academic_year_id.date_start or record.date_end > record.academic_year_id.date_end:
                raise ValidationError('Term dates must be within Academic Year dates!')
