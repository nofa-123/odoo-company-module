from odoo import api, fields, models



class RecordDiseas(models.Model):
    _name = "record.disease.family"
    _description = "record disease"
    _log_access = False

    personal_id = fields.Many2one('hospital.patient')
    disease = fields.Char(string='مرض')
    marital_state = fields.Selection([('mother', 'أم'), ('father', 'أب')], string='الأب أو الأم')
    relative = fields.Char(string='الاقارب')



    @api.model
    def name_create(self, name):
        return self.create({'personal_id': name}).name_get()[0]

