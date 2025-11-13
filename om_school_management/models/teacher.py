from odoo import models, fields, api
from datetime import date


class Teacher(models.Model):
    _name = 'school.teacher'
    _description = 'Teacher'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'employee_id desc'

    name = fields.Char(string='Teacher Name', required=True, tracking=True)
    employee_id = fields.Char(string='Employee ID', required=True, copy=False, readonly=True, default='New', tracking=True)
    date_of_birth = fields.Date(string='Date of Birth', required=True)
    age = fields.Integer(string='Age', compute='_compute_age', store=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender', required=True, tracking=True)

    # Contact Information
    email = fields.Char(string='Email', required=True)
    phone = fields.Char(string='Phone')
    mobile = fields.Char(string='Mobile', required=True)

    # Address
    street = fields.Char(string='Street')
    street2 = fields.Char(string='Street2')
    city = fields.Char(string='City')
    state_id = fields.Many2one('res.country.state', string='State')
    zip = fields.Char(string='Zip')
    country_id = fields.Many2one('res.country', string='Country')

    # Professional Information
    qualification = fields.Char(string='Qualification', required=True)
    specialization = fields.Char(string='Specialization')
    experience_years = fields.Integer(string='Years of Experience')
    date_of_joining = fields.Date(string='Date of Joining', default=fields.Date.today, required=True, tracking=True)
    department = fields.Char(string='Department')

    # Subjects taught
    subject_ids = fields.Many2many('school.subject', string='Subjects Teaching')

    # Class assigned
    class_ids = fields.Many2many('school.class', string='Classes Assigned')

    # Employment Information
    employment_type = fields.Selection([
        ('permanent', 'Permanent'),
        ('contract', 'Contract'),
        ('part_time', 'Part Time'),
        ('visiting', 'Visiting')
    ], string='Employment Type', default='permanent', required=True, tracking=True)

    salary = fields.Monetary(string='Salary', currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)

    # Additional Information
    photo = fields.Binary(string='Photo')
    nationality = fields.Many2one('res.country', string='Nationality')
    blood_group = fields.Selection([
        ('a+', 'A+'), ('a-', 'A-'),
        ('b+', 'B+'), ('b-', 'B-'),
        ('o+', 'O+'), ('o-', 'O-'),
        ('ab+', 'AB+'), ('ab-', 'AB-')
    ], string='Blood Group')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('resigned', 'Resigned'),
        ('terminated', 'Terminated')
    ], string='Status', default='draft', required=True, tracking=True)

    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text(string='Notes')

    # Emergency Contact
    emergency_contact_name = fields.Char(string='Emergency Contact Name')
    emergency_contact_phone = fields.Char(string='Emergency Contact Phone')
    emergency_contact_relation = fields.Char(string='Emergency Contact Relation')

    _sql_constraints = [
        ('employee_id_unique', 'unique(employee_id)', 'Employee ID must be unique!'),
        ('email_unique', 'unique(email)', 'Email must be unique!'),
    ]

    @api.model
    def create(self, vals):
        if vals.get('employee_id', 'New') == 'New':
            vals['employee_id'] = self.env['ir.sequence'].next_by_code('school.teacher') or 'New'
        return super(Teacher, self).create(vals)

    @api.depends('date_of_birth')
    def _compute_age(self):
        for record in self:
            if record.date_of_birth:
                today = date.today()
                record.age = today.year - record.date_of_birth.year - ((today.month, today.day) < (record.date_of_birth.month, record.date_of_birth.day))
            else:
                record.age = 0

    def action_activate(self):
        self.state = 'active'

    def action_resign(self):
        self.state = 'resigned'

    def action_terminate(self):
        self.state = 'terminated'

    def action_set_draft(self):
        self.state = 'draft'
