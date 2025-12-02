from odoo import api, fields, models



class PersonalDie(models.Model):
    _name = "personal.die"
    _description = "action personal die"
    _log_access = False
    _order = 'sequence,id'

    personal_id = fields.Many2one('hospital.patient')
    personal_name = fields.Char(string='إسم المتوفي')
    reason = fields.Char(string='سبب الوفاة')
    sequence = fields.Integer(string='Sequence', default=10)
    date_of_die = fields.Date(string='تاريخ الوفاة')


    @api.model
    def name_create(self, name):
        return self.create({'personal_name': name}).name_get()[0]

