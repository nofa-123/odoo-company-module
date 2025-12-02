from odoo import api, fields, models


class PrepareSleep(models.Model):
    _name = "prepare.sleep"
    _description = "prepare sleep"

    name = fields.Char(string='Name')
    active = fields.Boolean(string="نغم/لا", default=False, copy=False)
    note = fields.Text(string="ملاحظات")
    sequence = fields.Integer(string='Sequence')
    patient_sleep = fields.Many2one('patient.sleep')

    @api.returns('self', lambda value: value.id)
    def copy(self, default=None):
        if default is None:
            default = {}
        if not default.get('name'):
            default['name'] = self.name + "(copy)"
        default['sequence'] = 10
        return super(PrepareSleep, self).copy(default=default)

    _sql_constraints = [
        ('unique_tag_name', 'unique (name,active)', 'Name must be unique'),
        ('check_sequence', 'check(sequence > 0)', 'sequence must be not zero')
    ]


