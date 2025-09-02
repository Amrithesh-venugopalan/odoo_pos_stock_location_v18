# Odoo 18 POS Stock Location Fields Module

This module extends the `product.product` model with additional stock location fields and makes them available in the Point of Sale (POS) interface.

## Features

- **Stock Location Fields**: Add primary and secondary stock locations to products
- **Location Barcode**: Support for location barcodes for quick identification
- **Stock Quantity Limits**: Set minimum and maximum stock quantities
- **Location Notes**: Add custom notes for stock location information
- **Location Restrictions**: Mark products with location restrictions
- **POS Integration**: All fields are available in POS session data

## Custom Fields Added

1. `stock_location_id` - Primary stock location (Many2one to stock.location)
2. `secondary_location_id` - Secondary stock location (Many2one to stock.location)
3. `location_barcode` - Location barcode for quick identification
4. `min_stock_qty` - Minimum stock quantity to maintain
5. `max_stock_qty` - Maximum stock quantity allowed
6. `stock_location_notes` - Additional notes about stock location
7. `is_location_restricted` - Boolean flag for location restrictions

## Installation

### Method 1: Using the installation script
```bash
chmod +x install_odoo_pos_stock_location.sh
./install_odoo_pos_stock_location.sh
```

### Method 2: Manual installation
1. Copy the `odoo_pos_stock_location` folder to your Odoo addons directory
2. Restart Odoo service
3. Update the apps list in Odoo
4. Install the module from Apps menu

### Method 3: Command line installation
```bash
python3 /path/to/odoo-bin -d your_database -i odoo_pos_stock_location --stop-after-init
```

## Usage

### In Backend
1. Go to Inventory > Products > Products
2. Open any product
3. You'll see a new "Stock Locations" tab with all the custom fields

### In POS
The fields are automatically loaded into the POS session and can be accessed via JavaScript:

```javascript
// Get product stock location info
const product = this.env.pos.db.get_product_by_id(product_id);
const locationInfo = product.getStockLocationInfo();

// Check if product has location restrictions
const hasRestrictions = product.hasLocationRestrictions();

// Get primary location name
const locationName = product.getPrimaryLocationName();

// Check stock status
const stockStatus = product.getStockStatus(); // 'below_min', 'above_max', or 'normal'
```

## File Structure
```
odoo_pos_stock_location/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   └── product_product.py
├── views/
│   └── product_product_views.xml
├── security/
│   └── ir.model.access.csv
└── static/
    └── src/
        └── js/
            └── pos_product_extension.js
```

## Dependencies
- base
- product
- point_of_sale
- stock

## Version
18.0.1.0.0

## License
LGPL-3

## Support
For support and customization, please contact your Odoo developer.
