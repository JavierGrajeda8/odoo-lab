from odoo import fields, models, api


class CouponProgram(models.Model):
    _inherit = 'coupon.program'

    fixed_price_per_coupon = fields.Boolean('Precio Fijo por Cupon')
    discount_fixed_percentage = fields.Float('% de Descuento')

