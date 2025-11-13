from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import date


class Student(models.Model):
    _name = 'school.student'
    _description = 'Student'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'admission_number desc'

    name = fields.Char(string='Student Name', required=True, tracking=True)
    admission_number = fields.Char(string='Admission Number', required=True, copy=False, readonly=True, default='New', tracking=True)
    date_of_birth = fields.Date(string='Date of Birth', required=True, tracking=True)
    age = fields.Integer(string='Age', compute='_compute_age', store=True)
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other')
    ], string='Gender', required=True, tracking=True)
    blood_group = fields.Selection([
        ('a+', 'A+'), ('a-', 'A-'),
        ('b+', 'B+'), ('b-', 'B-'),
        ('o+', 'O+'), ('o-', 'O-'),
        ('ab+', 'AB+'), ('ab-', 'AB-')
    ], string='Blood Group')

    # Contact Information
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    mobile = fields.Char(string='Mobile')

    # Address
    street = fields.Char(string='Street')
    street2 = fields.Char(string='Street2')
    city = fields.Char(string='City')
    state_id = fields.Many2one('res.country.state', string='State')
    zip = fields.Char(string='Zip')
    country_id = fields.Many2one('res.country', string='Country')

    # Academic Information
    class_id = fields.Many2one('school.class', string='Current Class', tracking=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True, tracking=True)
    admission_date = fields.Date(string='Admission Date', default=fields.Date.today, required=True)

    # Parent/Guardian Information
    father_name = fields.Char(string="Father's Name", tracking=True)
    father_phone = fields.Char(string="Father's Phone")
    father_email = fields.Char(string="Father's Email")
    father_occupation = fields.Char(string="Father's Occupation")

    mother_name = fields.Char(string="Mother's Name", tracking=True)
    mother_phone = fields.Char(string="Mother's Phone")
    mother_email = fields.Char(string="Mother's Email")
    mother_occupation = fields.Char(string="Mother's Occupation")

    guardian_name = fields.Char(string="Guardian's Name")
    guardian_phone = fields.Char(string="Guardian's Phone")
    guardian_email = fields.Char(string="Guardian's Email")
    guardian_relation = fields.Char(string="Guardian's Relation")

    # Additional Information
    photo = fields.Binary(string='Photo')
    nationality = fields.Many2one('res.country', string='Nationality')
    religion = fields.Char(string='Religion')
    category = fields.Selection([
        ('general', 'General'),
        ('obc', 'OBC'),
        ('sc', 'SC'),
        ('st', 'ST'),
        ('other', 'Other')
    ], string='Category')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('admitted', 'Admitted'),
        ('active', 'Active'),
        ('alumni', 'Alumni'),
        ('terminated', 'Terminated')
    ], string='Status', default='draft', required=True, tracking=True)

    # Relations
    attendance_ids = fields.One2many('school.attendance', 'student_id', string='Attendance')
    grade_ids = fields.One2many('school.grade', 'student_id', string='Grades')
    fee_ids = fields.One2many('school.fee.payment', 'student_id', string='Fee Payments')

    active = fields.Boolean(default=True)
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text(string='Notes')

    # Statistics
    attendance_percentage = fields.Float(string='Attendance %', compute='_compute_attendance_percentage', store=True)
    total_fees = fields.Monetary(string='Total Fees', compute='_compute_total_fees', currency_field='currency_id')
    paid_fees = fields.Monetary(string='Paid Fees', compute='_compute_total_fees', currency_field='currency_id')
    pending_fees = fields.Monetary(string='Pending Fees', compute='_compute_total_fees', currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)

    _sql_constraints = [
        ('admission_number_unique', 'unique(admission_number)', 'Admission Number must be unique!'),
    ]

    @api.model
    def create(self, vals):
        if vals.get('admission_number', 'New') == 'New':
            vals['admission_number'] = self.env['ir.sequence'].next_by_code('school.student') or 'New'
        return super(Student, self).create(vals)

    @api.depends('date_of_birth')
    def _compute_age(self):
        for record in self:
            if record.date_of_birth:
                today = date.today()
                record.age = today.year - record.date_of_birth.year - ((today.month, today.day) < (record.date_of_birth.month, record.date_of_birth.day))
            else:
                record.age = 0

    @api.depends('attendance_ids', 'attendance_ids.state')
    def _compute_attendance_percentage(self):
        for record in self:
            total = len(record.attendance_ids)
            if total > 0:
                present = len(record.attendance_ids.filtered(lambda x: x.state == 'present'))
                record.attendance_percentage = (present / total) * 100
            else:
                record.attendance_percentage = 0.0

    @api.depends('fee_ids', 'fee_ids.state', 'fee_ids.amount')
    def _compute_total_fees(self):
        for record in self:
            total = sum(record.fee_ids.mapped('amount'))
            paid = sum(record.fee_ids.filtered(lambda x: x.state == 'paid').mapped('amount'))
            record.total_fees = total
            record.paid_fees = paid
            record.pending_fees = total - paid

    def action_admit(self):
        self.state = 'admitted'

    def action_activate(self):
        self.state = 'active'

    def action_make_alumni(self):
        self.state = 'alumni'

    def action_terminate(self):
        self.state = 'terminated'
