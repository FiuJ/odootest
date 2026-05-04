from odoo import fields, models

class ResPartner(models.Model):
    _inherit = 'res.partner'

    customer_priority = fields.Selection([
        ('low', 'Low'),
        ('normal', 'Normal'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ], string='Customer Priority', default='normal')