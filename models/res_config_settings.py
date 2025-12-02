# -*- coding: utf-8 -*-

from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    cancel_day = fields.Integer(string='Cancel Day', config_parameter='hygiene.cancel_day')
