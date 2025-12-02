from datetime import date
from odoo import api, fields, models, _
from odoo.exceptions import ValidationError
from dateutil import relativedelta


class Hospitalpatient(models.Model):
    _name = "hospital.patient"
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = "Hospitalpatient"

    name = fields.Char(string='اسم المريض', tracking=True)
    date_of_birth = fields.Date(string='تاريخ الميلاد')
    ref = fields.Char(string='Reference')
    doctor_id = fields.Many2one('res.users', string='طبيب الرعاية الاولية', tracking=True)
    operation_id = fields.Many2one('hospital.operation', string='الأقسام')
    age = fields.Integer(string='العمر', compute='_compute_age', inverse='_inverse_compute_age', search='_search_age',
                         tracking=True)
    gender = fields.Selection([('male', 'ذكر'), ('female', 'أنثي')], string='الجنس', tracking=True,
                              default='female')
    active = fields.Boolean(string="Active", default=True)
    appointment_id = fields.Many2one('hospital.appointment', string='Appointment')
    image = fields.Image(string='Image')
    tag_ids = fields.Many2many('patient.tag', string='Tags')
    appointment_count = fields.Integer(string='Appointment Count', compute='_compute_appointment_count', store=True)
    appointment_ids = fields.One2many("hospital.appointment", "patient_id", string="Appointments")
    doctor_one = fields.Many2many("hospital.doctor.one", string="الطبيب المحول")
    personal_die = fields.One2many("personal.die", "personal_id", string="تسجيل الوفاة")
    marital_state = fields.Selection([('married', 'Married'), ('single', 'Single')], string='الحالة الاجتماعية')
    plod_state = fields.Selection([('a', 'A'), ('b', 'B'), ('o', 'O')], string='فصيلة الدم')
    partner_name = fields.Char(string='إسم الزوج/ة')
    parent_name = fields.Char(string='الوالد')
    is_birthday = fields.Boolean(string='Birthday ?', compute='_compute_is_birthday')
    phone = fields.Char(string='Phone')
    email = fields.Char(string='Email')
    website = fields.Char(string='Website')
    address = fields.Char(string='address')
    address_two = fields.Char(string='address')
    occupation = fields.Char(string='occupation')
    weight = fields.Float(string='الوزن')
    height = fields.Float(string='الطول')
    heat = fields.Float(string='الحرارة')
    hart = fields.Integer(string='ضربات القلب')
    body_mass = fields.Float(string='كتلة الجسم')
    rr = fields.Char(string='معدل التنفس')
    pressure = fields.Char(string='ضغط الدم')
    o2 = fields.Char(string="نسبة الاوكسجين")
    bmi_stat = fields.Char(string="الحالة العامة للمريض")
    medical_history = fields.Text(string="سجل المريض السابق")
    record_disease = fields.One2many("record.disease", "personal_id", string="سجل الامراض")
    record_disease_family = fields.One2many("record.disease.family", "personal_id", string="سجل أمراض العائلة")
    past_surgery = fields.One2many("past.surgery", 'personal_id', string="العمليات الجراحية")
    on_family = fields.One2many("one.family", 'personal_id', string='فرد من العائلة')

    @api.depends('appointment_ids')
    def _compute_appointment_count(self):
        appointment_group = self.env['hospital.appointment'].read_group(domain=[], fields=['patient_id'],
                                                                        groupby=['patient_id'])
        for appointment in appointment_group:
            patient_id = appointment.get('patient_id')[0]
            patient_rec = self.browse(patient_id)
            patient_rec.appointment_count = appointment['patient_id_count']
            self -= patient_rec
        self.appointment_count = 0

    @api.model
    def create(self, vals):
        vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.patient')
        return super(Hospitalpatient, self).create(vals)

    def write(self, vals):
        if not self.ref and not vals.get('ref'):
            vals['ref'] = self.env['ir.sequence'].next_by_code('hospital.patient')
        return super(Hospitalpatient, self).write(vals)

    @api.ondelete(at_uninstall=False)
    def check_appointment(self):
        for rec in self:
            if rec.appointment_ids:
                raise ValidationError(_("cannot delete a patient wih appointment"))

    @api.depends('date_of_birth')
    def _compute_age(self):
        for rec in self:
            today = date.today()
            if rec.date_of_birth:
                rec.age = today.year - rec.date_of_birth.year
            else:
                rec.age = 1

    @api.depends('age')
    def _inverse_compute_age(self):
        today = date.today()
        for rec in self:
            rec.date_of_birth = today - relativedelta.relativedelta(years=rec.age)

    def _search_age(self, operator, value):
        date_of_birth = date.today() - relativedelta.relativedelta(years=value)
        start_of_year = date_of_birth.replace(day=1, month=1)
        end_of_year = date_of_birth.replace(day=31, month=12)
        return [('date_of_birth', '>=', start_of_year), ('date_of_birth', '<', end_of_year)]

    def name_get(self):
        return [(record.id, "[%s] : %s" % (record.ref, record.name)) for record in self]

    def action_test(self):
        return

    @api.depends('date_of_birth')
    def _compute_is_birthday(self):
        is_birthday = False
        for rec in self:
            if rec.date_of_birth:
                today = date.today()
                if today.day == rec.date_of_birth.day and today.month == rec.date_of_birth.month:
                    is_birthday = True
            rec.is_birthday = is_birthday

    def action_view_appointments(self):
        return {
            'name': _('Appointment'),
            'res_model': 'hospital.appointment',
            'view_mode': 'list,form,calendar,activity',
            'target': 'current',
            'context': {'default_patient_id': self.id},
            'domain': [('patient_id', '=', self.id)],
            'type': 'ir.actions.act_window',
        }
