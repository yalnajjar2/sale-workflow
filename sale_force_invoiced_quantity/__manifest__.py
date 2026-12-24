# Copyright (C) 2024 Cetmix OÜ
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Sale Force Invoiced Quantity",
    "summary": "Add manual invoice quantity in sales order lines",
    "version": "19.0.1.0.1",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "category": "sale",
    "license": "AGPL-3",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "depends": ["sale_force_invoiced"],
    "data": [
        "views/sale_order.xml",
    ],
    "demo": [
        "demo/demo_product.xml",
        "demo/demo_sale_order.xml",
    ],
    "installable": True,
}
