# Copyright 2021 Patrick Wilson <patrickraymondwilson@gmail.com>
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Sale Order Tags",
    "summary": """Adds Tags to Sales Orders.""",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "category": "Sale",
    "version": "19.0.1.0.0",
    "license": "AGPL-3",
    "depends": ["crm", "sale_management"],
    "data": [
        "data/sale_order_tag_data.xml",
        "security/ir.model.access.csv",
        "security/sale_order_tag_security.xml",
        "views/sale_order_tag.xml",
        "views/sale_order.xml",
    ],
    "application": False,
    "development_status": "Beta",
    "maintainers": ["yalnajjar2"],
}
