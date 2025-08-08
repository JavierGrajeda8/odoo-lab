from odoo import fields, models, api, _
from odoo.exceptions import UserError
from odoo.osv import expression


class SaleCouponApplyCode(models.TransientModel):
    _inherit = 'sale.coupon.apply.code'

    def process_coupon(self):
        """
        Apply the entered coupon code if valid, raise an UserError otherwise.
        """
        current_context = dict(self.env.context)
        current_context.update({'coupon': self.coupon_code})
        sale_order = self.env['sale.order'].browse(self._context.get('active_id'))
        sale_order = sale_order.with_context(current_context)
        sale_order.note += f'Cupón aplicado -> código: {self.coupon_code}\n'

        # Call the super method to proceed with the existing logic
        super(SaleCouponApplyCode, self.with_context(current_context)).process_coupon()
