# Copyright 2026 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "Sale Product Multiple Qty",
    "summary": "Allows defining a sales quantity multiple on products.",
    "version": "19.0.1.0.0",
    "category": "Sales",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["sale"],
    "maintainers": ["yalnajjar2"],
    "data": [
        # Views
        "views/product_product_view.xml",
        "views/product_template_view.xml",
    ],
}
