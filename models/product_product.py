from odoo import api, fields, models


class ProductProduct(models.Model):
    """Extend product.product to add stock location fields"""
    _inherit = 'product.product'

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Add custom fields to POS data loading"""
        data = super()._load_pos_data_fields(config_id)

        # Add our custom fields to the POS data
        print('data exist :', data)
        custom_fields = [
            'stock_quant_ids',
        ]

        data.extend(custom_fields)
        print('after :', data)
        return data
