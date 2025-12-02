from odoo import api, fields, models


class PatientSleep(models.Model):
    _name = "patient.sleep"
    _description = "patient sleep"
    _log_access = False

    patient_id = fields.Many2one('hospital.patient', string='إسم المريض', ondelete='cascade')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب ', ondelete='cascade')
    disease_one = fields.Many2one('record.disease', string='المرض', ondelete='cascade')
    sleeep = fields.Many2many('prepare.sleep', 'name', ondelete='cascade')
    date_of_sleep = fields.Date(string='تاريخ التنويم')
    date_of_out = fields.Date(string='تاريخ الخروج')
    name_one = fields.Char(string='إسم قريب المريض')
    phone_one = fields.Char(string='رقم قريب المريض')
    no_cash = fields.Boolean(string="غير نقدي", default=False, copy=False)
    doctor_del = fields.Many2one('hospital.doctor.one', string='الطبيب المحول', ondelete='cascade')
    no_pay = fields.Boolean(string="إعفاء من الفاتورة", default=False, copy=False)
    room = fields.Selection([('room', 'غرفة'), ('sweet', 'جناح')], string='حالة المريض')
    kind_of_sleep = fields.Selection([('sleep', 'عادي'), ('sleep2', 'فاجر')], string='حالة المريض')
    num_bed = fields.Integer(string='رقم السرير')
    operation_id = fields.Many2one('hospital.operation', string='الأقسام')
    police = fields.Boolean(string="حالة قانونية", default=False, copy=False)
    police_report = fields.Selection([('no', 'لا'), ('yes', 'نعم')], string='تم إبلاغ الشرطة')

    @api.model
    def name_create(self, name):
        return self.create({'doctor_pre': name}).name_get()[0]

