from odoo import api, fields, models


class MedicineProduct(models.Model):
    _name = "product.medicine"
    _description = " product medicine"
    _log_access = False

    puy = fields.Boolean(string="يمكن بيعها", default=False, copy=False)
    sale = fields.Boolean(string="يمكن شراءها", default=False, copy=False)
    way = fields.Char(string='طريقة تناولة')
    medicine_name = fields.Char(string='إسم المنتج')
    image = fields.Image(string='Image')
    effect = fields.Char(string='المادة الفعالة')
    effect_med = fields.Char(string='التاثير العلاجي')
    feedback_med = fields.Char(string='ردود الفعل السلبية')
    company = fields.Char(string='شركة الدواء')
    dose = fields.Float(string='الجرعة')
    bearing = fields.Boolean(string="تحزير الحمل", default=False, copy=False)
    lactation = fields.Boolean(string="تحزير الرضاعة", default=False, copy=False)
    bearing_lactation = fields.Text(string='الحمل والرضاعة ')
    note = fields.Text(string='ملاحظات ')
    note_2 = fields.Text(string='مؤشرات ')
    kind_of_product = fields.Selection([('a', 'إستهلاكي'), ('b', 'خدمي')], string='نوع المنتج')
    kind_of_product_hos = fields.Selection([('a', 'دواء'), ('b', 'تطعيم')], string='نوع منتج المستشفي')
    product_cat = fields.Selection([('a', 'عادي'), ('b', 'به تحزير')], string='فئة المنتج')
    inside_ref = fields.Char(string='مرجع داخلي')
    code = fields.Char(string='باركود')
    price = fields.Float(string='سعر المنتج')
    tax = fields.Float(string='ضريبة المنتج')
    cost = fields.Float(string='التكلفة')
    note_3 = fields.Text(string='ملاحظات داخلية ')
    factory = fields.Char(string='الصانع')
    factory_name = fields.Char(string='إسم منتج الشركة المصنعة')
    factory_code = fields.Char(string='كود منتج الشركة المصنعة')
    factory_url = fields.Char(string='الموقع  الاكتروني  الشركة ')

    @api.model
    def name_create(self, name):
        return self.create({'medicine_name': name}).name_get()[0]

