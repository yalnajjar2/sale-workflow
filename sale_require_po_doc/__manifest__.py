# Copyright (C) 2021 Open Source Integrators
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Sale Orders Require PO or Sales Documentation",
    "summary": "Require purchase order documentation on sale orders",
    "version": "19.0.1.1.1",
    "license": "AGPL-3",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "category": "Sales",
    "depends": ["sale_management"],
    "data": [
        "views/res_partner_view.xml",
        "views/sale_order_view.xml",
        "views/res_config_settings.xml",
    ],
    "auto_install": False,
    "application": False,
    "installable": True,
}
