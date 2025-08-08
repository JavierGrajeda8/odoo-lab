from odoo import fields, models, api, _
import random
import string
from odoo.exceptions import UserError
from datetime import timedelta, datetime
from odoo.tools.float_utils import float_round


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    coupon_count = fields.Integer('# de Cupones')

    def _create_coupon(self):
        self.ensure_one()
        # Define the coupon code generation logic
        coupon_code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

        # Check if a coupon program exists, or create one if necessary
        coupon_program = self.env['coupon.program'].search(
            [('fixed_price_per_coupon', '=', True), ('company_id', '=', self.env.company.id)], limit=1)
        if not coupon_program:
            raise UserError(_('No existe programa de cupones, cree uno primero'))

        # Create the coupon in the `coupon.coupon` model
        coupon = self.env['coupon.coupon'].create({
            'program_id': coupon_program.id,
            'code': coupon_code,
            'expiration_date': fields.Date.today() + timedelta(days=coupon_program.validity_duration),
            'discount_amount': float_round(self.amount_total * coupon_program.discount_fixed_percentage,
                                           precision_digits=2),
            'partner_id': self.partner_id.id,
            'origin_order_id': self.id
        })

        self.coupon_count += 1
        # Link the coupon to the current sale order
        # self.write({'coupon_id': coupon.id})

        # Optional: return the coupon or send a notification
        return coupon

    # Optionally, you can create a button to trigger this method in the sale order form view
    def action_generate_coupon(self):
        self._create_coupon()

    def _get_reward_values_discount_fixed_amount(self, program):
        if program.fixed_price_per_coupon:
            coupon = self.env.context.get('coupon')
            coupon_id = self.env['coupon.coupon'].search([('code', 'like', coupon)], limit=1)

            total_amount = sum(self._get_base_order_lines(program).mapped('price_total'))
            fixed_amount = coupon_id._compute_program_amount('discount_amount', self.currency_id)
            if total_amount < fixed_amount:
                return total_amount
            else:
                return fixed_amount
        else:
            return super(SaleOrder, self)._get_reward_values_discount_fixed_amount(program)
