from odoo import api, fields, models



class PastSurgerys(models.Model):
    _name = "past.surgery"
    _description = "past Surgerys"
    _log_access = False
    _order = 'sequence,id'
    personal_id = fields.Many2one('hospital.patient')
    date_of_die = fields.Date(string='تاريخ العملية')
    doctor_name = fields.Char(string='الطبيب')
    description = fields.Text(string='التفاصيل')
    complication = fields.Text(string='المضاعفات')
    result = fields.Text(string='النتيجة')
    hospital_name = fields.Char(string='إسم المستشفي')
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'doctor_name': name}).name_get()[0]

