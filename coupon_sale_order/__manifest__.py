# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'Cupon desde orden de venta',
    'category': 'Other',
    'summary': 'Crear cupon desde orden de ventas y enviarlo al cliente',
    'sequence': '10',
    'author': 'Víctor Díaz, Inversiones Díaz Santandrea S.A.',
    'company': 'Inversiones Díaz Santandrea S.A.',
    'website': 'https://www.desantandrea.com',
    'maintainer': 'Inversiones Díaz Santandrea S.A.',
    'support': 'diazvictor@desantandrea.com',
    'depends': ['sale', 'sale_promotion'],
    'demo': [],
    'data': [
        #'security/ir.model.access.csv',
        'views/coupon_program.xml',
        'views/coupon_coupon.xml',
        'views/sale_order.xml',
        'views/coupon_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'images': ['static/description/banner.jpeg'],
    'qweb': [],
}
