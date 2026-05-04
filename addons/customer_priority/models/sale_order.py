from odoo import fields, models

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    customer_priority = fields.Selection(
        related='partner_id.customer_priority',
        string='Customer Priority',
        store=True, 
        readonly=True,
    )