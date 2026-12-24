# Copyright 2026 Tecnativa - Andrii Kompaniiets
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Product brand in sale elaboration report",
    "summary": "Show product brand in sale elaboration report",
    "version": "19.0.1.0.0",
    "category": "Sale",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "maintainers": ["yalnajjar2"],
    "license": "AGPL-3",
    "application": False,
    "installable": True,
    "depends": ["sale_elaboration", "product_brand"],
    "data": ["views/stock_move_report_views.xml"],
}
