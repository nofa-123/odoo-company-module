from odoo import api, fields, models


class lab(models.Model):
    _name = "hp.lab"
    _description = "lab"
    _log_access = False

    personal_id = fields.Many2one('hospital.patient', string='إسم المريض')
    date_of_die = fields.Date(string='تاريخ العينة')
    doctor_pre = fields.Many2one('hospital.doctors', string='الطبيب ', ondelete='cascade')
    type_test = fields.Selection([('dease', 'علم الامراض'), ('dease2', 'عينة اورام')], string='نوع الاختبار', default='dease')
    ather_lab = fields.Boolean(string="إرسال الي مختبر أخر", default=False, copy=False)
    test = fields.Char(string='الاختبار')
    test_time = fields.Float(string='زمن الاختبار')
    test_price = fields.Float(string='سعر الاختبار')



    @api.model
    def name_create(self, name):
        return self.create({'type_test': name}).name_get()[0]

