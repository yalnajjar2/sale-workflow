# Copyright 2020 ACSONE SA/NV
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Sale Transaction Form Link",
    "summary": """
        Allows to display a link to payment transactions on Sale Order form view.""",
    "version": "19.0.1.1.0",
    "license": "AGPL-3",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "maintainers": ["yalnajjar2"],
    "depends": [
        "payment",
        "sale",
    ],
    "data": [
        "views/sale_order.xml",
    ],
    "demo": [
        "demo/payment_transaction.xml",
    ],
}
