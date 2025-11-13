from odoo import models, fields, api
from odoo.exceptions import ValidationError


class FeeStructure(models.Model):
    _name = 'school.fee.structure'
    _description = 'Fee Structure'
    _order = 'academic_year_id desc, class_id'

    name = fields.Char(string='Fee Structure Name', required=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)
    class_id = fields.Many2one('school.class', string='Class', required=True)

    fee_line_ids = fields.One2many('school.fee.structure.line', 'fee_structure_id', string='Fee Lines')

    total_amount = fields.Monetary(string='Total Amount', compute='_compute_total_amount', store=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)

    state = fields.Selection([
        ('draft', 'Draft'),
        ('active', 'Active'),
        ('closed', 'Closed')
    ], string='Status', default='draft', required=True)

    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)
    notes = fields.Text(string='Notes')

    @api.depends('fee_line_ids', 'fee_line_ids.amount')
    def _compute_total_amount(self):
        for record in self:
            record.total_amount = sum(record.fee_line_ids.mapped('amount'))

    def action_activate(self):
        self.state = 'active'

    def action_close(self):
        self.state = 'closed'

    def action_set_draft(self):
        self.state = 'draft'


class FeeStructureLine(models.Model):
    _name = 'school.fee.structure.line'
    _description = 'Fee Structure Line'

    fee_structure_id = fields.Many2one('school.fee.structure', string='Fee Structure', required=True, ondelete='cascade')
    fee_type_id = fields.Many2one('school.fee.type', string='Fee Type', required=True)
    amount = fields.Monetary(string='Amount', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    is_optional = fields.Boolean(string='Is Optional', default=False)
    description = fields.Text(string='Description')


class FeeType(models.Model):
    _name = 'school.fee.type'
    _description = 'Fee Type'
    _order = 'name'

    name = fields.Char(string='Fee Type', required=True)
    code = fields.Char(string='Code', required=True)
    description = fields.Text(string='Description')
    active = fields.Boolean(default=True)

    _sql_constraints = [
        ('code_unique', 'unique(code)', 'Fee Type Code must be unique!'),
    ]


class FeePayment(models.Model):
    _name = 'school.fee.payment'
    _description = 'Fee Payment'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'payment_date desc'

    name = fields.Char(string='Payment Reference', required=True, copy=False, readonly=True, default='New', tracking=True)
    student_id = fields.Many2one('school.student', string='Student', required=True, ondelete='cascade', tracking=True)
    class_id = fields.Many2one(related='student_id.class_id', string='Class', store=True, readonly=True)
    academic_year_id = fields.Many2one('school.academic.year', string='Academic Year', required=True)

    payment_date = fields.Date(string='Payment Date', required=True, default=fields.Date.today, tracking=True)
    due_date = fields.Date(string='Due Date', tracking=True)

    fee_type_id = fields.Many2one('school.fee.type', string='Fee Type', required=True)
    amount = fields.Monetary(string='Amount', required=True, currency_field='currency_id', tracking=True)
    paid_amount = fields.Monetary(string='Paid Amount', currency_field='currency_id', tracking=True)
    pending_amount = fields.Monetary(string='Pending Amount', compute='_compute_pending_amount', store=True, currency_field='currency_id')

    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)

    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('cheque', 'Cheque'),
        ('online', 'Online Payment'),
        ('card', 'Card Payment')
    ], string='Payment Method', tracking=True)

    transaction_id = fields.Char(string='Transaction ID')
    cheque_number = fields.Char(string='Cheque Number')
    bank_name = fields.Char(string='Bank Name')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('partial', 'Partially Paid'),
        ('paid', 'Paid'),
        ('overdue', 'Overdue'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', required=True, tracking=True, compute='_compute_state', store=True)

    remarks = fields.Text(string='Remarks')
    company_id = fields.Many2one('res.company', string='Company', default=lambda self: self.env.company)

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('school.fee.payment') or 'New'
        return super(FeePayment, self).create(vals)

    @api.depends('amount', 'paid_amount')
    def _compute_pending_amount(self):
        for record in self:
            record.pending_amount = record.amount - record.paid_amount

    @api.depends('paid_amount', 'amount', 'due_date')
    def _compute_state(self):
        today = fields.Date.today()
        for record in self:
            if record.state == 'cancelled':
                continue
            elif record.paid_amount >= record.amount:
                record.state = 'paid'
            elif record.paid_amount > 0:
                record.state = 'partial'
            elif record.due_date and record.due_date < today and record.paid_amount == 0:
                record.state = 'overdue'
            elif record.paid_amount == 0:
                record.state = 'pending'

    def action_make_payment(self):
        """Open wizard to make payment"""
        return {
            'name': 'Make Payment',
            'type': 'ir.actions.act_window',
            'res_model': 'school.fee.payment.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_payment_id': self.id}
        }

    def action_cancel(self):
        self.state = 'cancelled'

    def action_set_draft(self):
        self.state = 'draft'


class FeePaymentWizard(models.TransientModel):
    _name = 'school.fee.payment.wizard'
    _description = 'Fee Payment Wizard'

    payment_id = fields.Many2one('school.fee.payment', string='Fee Payment', required=True)
    payment_date = fields.Date(string='Payment Date', required=True, default=fields.Date.today)
    amount = fields.Monetary(string='Amount to Pay', required=True, currency_field='currency_id')
    currency_id = fields.Many2one('res.currency', string='Currency', default=lambda self: self.env.company.currency_id)
    payment_method = fields.Selection([
        ('cash', 'Cash'),
        ('bank_transfer', 'Bank Transfer'),
        ('cheque', 'Cheque'),
        ('online', 'Online Payment'),
        ('card', 'Card Payment')
    ], string='Payment Method', required=True)
    transaction_id = fields.Char(string='Transaction ID')
    cheque_number = fields.Char(string='Cheque Number')
    bank_name = fields.Char(string='Bank Name')
    remarks = fields.Text(string='Remarks')

    @api.constrains('amount', 'payment_id')
    def _check_amount(self):
        for record in self:
            if record.amount <= 0:
                raise ValidationError('Payment amount must be greater than zero!')
            if record.amount > record.payment_id.pending_amount:
                raise ValidationError('Payment amount cannot be greater than pending amount!')

    def action_confirm_payment(self):
        """Confirm the payment and update the fee payment record"""
        self.payment_id.write({
            'paid_amount': self.payment_id.paid_amount + self.amount,
            'payment_method': self.payment_method,
            'transaction_id': self.transaction_id,
            'cheque_number': self.cheque_number,
            'bank_name': self.bank_name,
            'remarks': self.remarks,
        })
        return {'type': 'ir.actions.act_window_close'}
