from odoo import api, fields, models


class medicine(models.Model):
    _name = "hp.medicine"
    _description = "medicine"
    _log_access = False

    medicine_name = fields.Char(string='إسم الدواء')
    effect = fields.Char(string='المادة الفعالة')
    dose = fields.Text(string='الجرعة')
    comment = fields.Text(string='تعليق')
    prescription_id = fields.Many2one('doctor.prescription')
    disease_one = fields.Many2one('record.disease', string='المرض')
    date_of_die = fields.Date(string='تاريخ الروشتة')
    replace = fields.Boolean(string="السماح بالاستبدال", default=False, copy=False)
    qty = fields.Integer(string="الكمية", default=1)
    all_medicine = fields.Many2one('all.medicine')

    @api.model
    def name_create(self, name):
        return self.create({'medicine_name': name}).name_get()[0]

