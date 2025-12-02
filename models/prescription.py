from odoo import api, fields, models


class prescriptin(models.Model):
    _name = "doctor.prescription"
    _description = "prescription"
    _log_access = False
    _order = 'sequence,id'

    patient_id = fields.Many2one('hospital.patient', string='إسم المريض', ondelete='cascade')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب المحرر للوصفة', ondelete='cascade')
    disease_one = fields.Many2one('record.disease', string='المرض', ondelete='cascade')
    medicine_id = fields.One2many('hp.medicine', 'prescription_id', string='العلاج')
    medicine = fields.Many2one('hp.medicine',  string='العلاج')
    date_of_die = fields.Date(string='تاريخ الروشتة')
    note = fields.Text(string='ملاحظات الوصفة الطبية')
    bearing = fields.Boolean(string="تحزير الحمل", default=False, copy=False)
    appointment_ids = fields.Many2one("hospital.appointment", string="الموعد")
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'doctor_pre': name}).name_get()[0]

