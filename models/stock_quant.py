# -*- coding: utf-8 -*-
from odoo import api, models


class StockQuant(models.Model):
    """Inherit stock.quant to load data for POS"""
    _inherit = 'stock.quant'

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Define fields to load for POS"""
        return [
            'id',
            'inventory_quantity_auto_apply',
            'location_id'
        ]

    @api.model
    def _load_pos_data_domain(self, config_id):
        """Define domain for loading stock quants"""
        # Get the POS config
        pos_config = self.env['pos.config'].browse(config_id)

        # Filter quants for locations available to this POS
        # You can customize this domain based on your needs
        domain = []
        return domain

    def _load_pos_data(self, data):
        """Load stock quant data with manual location handling"""
        config_id = data['pos.config']['data'][0]['id']

        domain = self._load_pos_data_domain(config_id)
        fields = self._load_pos_data_fields(config_id)

        quants = self.search_read(domain, fields)

        # Manually ensure location_id is properly formatted
        for quant in quants:
            if quant.get('location_id'):
                # Ensure it's in [id, name] format
                if isinstance(quant['location_id'], int):
                    location = self.env['stock.location'].browse(quant['location_id'])
                    quant['location_id'] = [location.id, location.name]
        print('quants :',quants)
        print('fields :',fields)
        return {
            'data': quants,
            'fields': fields,
        }