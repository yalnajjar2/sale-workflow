# Copyright 2020-21 ForgeFlow S.L.
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

{
    "name": "Sale Stock Delivery Address",
    "summary": "Delivery address handling between sale and stock",
    "version": "19.0.1.0.0",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "category": "Sales Management",
    "license": "AGPL-3",
    "development_status": "Production/Stable",
    "depends": ["sale_stock", "sale_stock_reference_by_line"],
    "data": ["views/sale_order_view.xml", "views/res_partner_view.xml"],
    "installable": True,
}
