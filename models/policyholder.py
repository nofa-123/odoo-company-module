from odoo import api, fields, models


class PoliceHolder(models.Model):
    _name = "police.holder"
    _description = "patient sleep"
    _log_access = False

    patient_id = fields.Many2one('hospital.patient', string='إسم المريض', ondelete='cascade')
    company = fields.Char(string='شركة التامين')
    police_id = fields.Char(string='رقم البوليسة')
    active = fields.Boolean(string="نشط", default=False, copy=False)
    note = fields.Char(string='ملاحظات')
    price = fields.Float(string='قيمة التامين')
    date_of_per = fields.Date(string='الصلاحية')


    @api.model
    def name_create(self, name):
        return self.create({'company': name}).name_get()[0]

