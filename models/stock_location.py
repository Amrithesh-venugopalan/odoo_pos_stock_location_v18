# -*- coding: utf-8 -*-
from odoo import api, models


class StockLocation(models.Model):
    """Inherit stock.quant to load data for POS"""
    _inherit = 'stock.location'

    @api.model
    def _load_pos_data_fields(self, config_id):
        """Define fields to load for POS"""
        return [
            'id',
            'name',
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
        """Load stock quant data for POS"""
        config_id = data['pos.config']['data'][0]['id']

        # Get domain and fields
        domain = self._load_pos_data_domain(config_id)
        fields = self._load_pos_data_fields(config_id)

        # Load the actual data
        quants = self.search_read(domain, fields)


        return {
            'data': quants,
            'fields': fields,
        }