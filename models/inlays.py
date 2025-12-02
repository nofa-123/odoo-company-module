from odoo import api, fields, models


class inlays(models.Model):
    _name = "hp.inlays"
    _description = "inlays"
    _log_access = False

    patient_id = fields.Many2one('hospital.patient', string='إسم المريض', ondelete='cascade')
    inlays_name = fields.Selection([('a', 'شلل'), ('b', 'كرونا ')], string='إسم التطعيم')
    date = fields.Date(string='تاريخ الاستحقاق')
    date_1 = fields.Date(string='تاريخ معين')
    date_next_dose = fields.Date(string='تاريخ الجرعة التالية')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب ', ondelete='cascade')
    dose = fields.Integer(string='الجرعة')
    comment = fields.Char(string='الملاحظات الطبية')

    @api.model
    def name_create(self, name):
        return self.create({'medicine_name': name}).name_get()[0]

