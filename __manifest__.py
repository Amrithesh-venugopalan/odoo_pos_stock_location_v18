{
    'name': 'POS Stock Location Fields',
    'version': '18.0.1.0.0',
    'category': 'Point of Sale',
    'summary': 'Add stock location fields to POS products',
    'description': '''
        This module extends product.product with additional fields
        and makes them available in the POS interface.

        Features:
        - Add stock location fields to products
        - Load custom fields into POS session
        - Display fields in POS product templates
    ''',
    'author': 'Your Company',
    'website': 'https://www.yourcompany.com',
    'depends': ['base', 'product', 'point_of_sale', 'stock'],
    'data': [
        # 'security/ir.model.access.csv',
        # 'views/product_product_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'odoo_pos_stock_location/static/src/**/*',
        ],
    },
    'installable': True,
    'auto_install': False,
    'application': False,
    'license': 'LGPL-3',
}