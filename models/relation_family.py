from odoo import api, fields, models



class onefamily(models.Model):
    _name = "one.family"
    _description = "one.family"
    _log_access = False

    personal_id = fields.Many2one('hospital.patient')
    one_family = fields.Char(string='فرد من العائلة')
    relation = fields.Char(string='صلة القرابة')

    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'one_family': name}).name_get()[0]

