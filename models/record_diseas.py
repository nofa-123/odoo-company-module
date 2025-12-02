from odoo import api, fields, models



class RecordDiseas(models.Model):
    _name = "record.disease"
    _description = "record disease"
    _log_access = False
    _order = 'sequence,id'

    personal_id = fields.Many2one('hospital.patient')
    disease = fields.Char(string='مرض')
    diagnoses = fields.Char(string='التشخيض')
    doctor = fields.Char(string='الطبيب')
    medicine = fields.Char(string='العلاج')
    sequence = fields.Integer(string='Sequence', default=10)

    @api.model
    def name_create(self, name):
        return self.create({'personal_id': name}).name_get()[0]

