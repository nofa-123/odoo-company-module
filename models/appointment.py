import random
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class HospitalAppointment(models.Model):
    _name = "hospital.appointment"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = "HospitalAppointment"
    _order = 'id desc'
    _rec_name = 'ref'

    name = fields.Char(string='sequence', default='New')
    patient_id = fields.Many2one('hospital.patient', string='patient', ondelete='cascade')
    doc_id = fields.Many2one('hospital.doctors', string='الطبيب', ondelete='cascade')
    gender = fields.Selection(related='patient_id.gender', string='النوع')
    appointment_time = fields.Datetime(string='Appointment Time', default=fields.Datetime.now)
    booking_date = fields.Date(string='Booking Date', default=fields.Date.context_today)
    ref = fields.Char(string='Reference', help='Reference for the patient')
    prescription = fields.Html(string="Prescription")
    priority = fields.Selection([
        ('0', 'Normal'),
        ('1', 'Low'),
        ('2', 'High'),
        ('3', 'Very High')], string="Priority")
    state = fields.Selection([
        ('draft', 'Draft'),
        ('in_consultation', 'In Consultation'),
        ('done', 'Done'),
        ('cancel', 'Cancel')], default='draft', string="الحالة", required=True)
    pharmacy_line_ids = fields.One2many("appointment.pharmacy.line", 'appointment_id', string="Pharmacy Line")
    hide_sales_price = fields.Boolean(string='إخفاء سعر البيع')
    operation_id = fields.Many2one('hospital.operation', string='operation')
    progress = fields.Integer(string='تقييم', compute='_compute_progress')
    duration = fields.Float(string='المدة')
    company_id = fields.Many2one('res.company', 'Company', default=lambda self: self.env.company, ondelete='cascade')
    currency_id = fields.Many2one('res.currency', related='company_id.currency_id')
    amount_total = fields.Monetary(string='Total', compute='_compute_amount_total', currency_field='currency_id')
    prescription_id = fields.Many2one('doctor.prescription')
    disease_one = fields.Many2one('record.disease', string='المرض', ondelete='cascade')
    complaint = fields.Text(string='الشكاوي')
    rec_des = fields.Text(string='سجل الحالة المرضية الحالية')
    past_rec = fields.Text(string='السجل الماضي')
    note = fields.Text(string='الشكاوي')

    @api.onchange('patient_id')
    def onchange_patient_id(self):
        self.ref = self.patient_id.ref

    @api.model
    def create(self, vals):
        vals['name'] = self.env['ir.sequence'].next_by_code('hospital.appointment')
        return super(HospitalAppointment, self).create(vals)

    def write(self, vals):
        if not self.name and not vals.get('name'):
            vals['name'] = self.env['ir.sequence'].next_by_code('hospital.appointment')
        return super(HospitalAppointment, self).write(vals)

    def unlink(self):
        if self.state == "done":
            raise ValidationError(_("cannot delete this appointment"))
        return super(HospitalAppointment, self).unlink()

    def action_test(self):
        return {
            'type': 'ir.actions.act_url',
            'url': 'https://www.odoo.com'
        }

    def action_notification(self):
        message = 'Button check success'
        action = self.env.ref("hygiene.action_hospital_appointment")
        return {
            'type': 'ir.actions.client',
            'tag': 'display_notification',
            'params': {
                'type': 'success',
                'title': _('Click to open the patient record'),
                'message': message,
                'links': [{
                    'label': self.patient_id.name,
                    'url': f'#action={action.id}&id={self.patient_id.id}&model=hospital.patient',
                }],
                'sticky': False,
                'next': {
                    'type': 'ir.actions.act_window',
                    'res_model': 'hospital.patient',
                    'res_id': 'self.patient_id.id',
                    'views': [(False, 'form')]
                }
            }
        }

    def action_share_whatsapp(self):
        if not self.patient_id.phone:
            raise ValidationError(_("missing phone number in record"))
        message = 'Hi %s' % self.patient_id.name
        whatsapp_api_url = 'https://api.whatsapp.com/send?phone=%s&text=%s' % (self.patient_id.phone, message)

        self.message_post(body=message, subject='whatsapp message')
        return {
            'type': 'ir.actions.act_url',
            'target': 'new',
            'url': whatsapp_api_url
        }

    def action_in_consultation(self):
        for rec in self:
            if rec.state == 'draft':
                rec.state = 'in_consultation'

    def action_done(self):
        for rec in self:
            rec.state = 'done'
            return {
                'effect': 'slow',
                'message': 'Done',
                'type': 'rainbow_man'
            }

    def action_cancel(self):
        action = self.env.ref('hygiene.action_cancel_appointment').read()[0]
        return action

    def action_draft(self):
        for rec in self:
            rec.state = 'draft'

    @api.depends('state')
    def _compute_progress(self):
        for rec in self:
            if rec.state == 'draft':
                progress = random.randrange(0, 25)
            elif rec.state == 'in_consultation':
                progress = random.randrange(25, 99)
            elif rec.state == 'done':
                progress = 100
            else:
                progress = 0
            rec.progress = progress

    @api.depends('pharmacy_line_ids')
    def _compute_amount_total(self):
        for rec in self:
            amount_total = 0
            for line in rec.pharmacy_line_ids:
                amount_total += line.price_subtotal
            rec.amount_total = amount_total

    class AppointmentPharmacyLine(models.Model):
        _name = "appointment.pharmacy.line"
        _description = 'Appointment Pharmacy Line'
        product_id = fields.Many2one('product.product', required=True)
        price_unit = fields.Float(digits='product.product')
        qty = fields.Integer(string="Quantity", default=1)
        appointment_id = fields.Many2one('hospital.appointment', string='Appointment')
        currency_id = fields.Many2one('res.currency', related='appointment_id.currency_id')
        price_subtotal = fields.Monetary(string='subtotal', compute="_compute_price_subtotal")

        @api.depends('price_unit', 'qty')
        def _compute_price_subtotal(self):
            for rec in self:
                rec.price_subtotal = rec.price_unit * rec.qty




