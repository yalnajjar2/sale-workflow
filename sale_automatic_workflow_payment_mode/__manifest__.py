# © 2016 Camptocamp SA, Sodexis
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

{
    "name": "Sale Automatic Workflow - Payment Mode",
    "version": "19.0.1.0.0",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "license": "AGPL-3",
    "category": "Sales Management",
    "depends": ["sale_automatic_workflow", "account_payment_sale"],  # oca/bank-payment
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "data": [
        "views/account_payment_mode_views.xml",
    ],
    "installable": True,
    "auto_install": True,
}
