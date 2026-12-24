# Copyright 2026 OpenStudio SAS
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

{
    "name": "Sale Partner Sale Contact on Project",
    "summary": "Propagate sale contact from sale orders to projects",
    "version": "19.0.1.0.0",
    "category": "Sales Management",
    "website": "https://github.com/yalnajjar2/sale-workflow",
    "author": "Yahya alnajjar <y.alnajjar@outlook.sa>",
    "maintainers": ["yalnajjar2"],
    "license": "LGPL-3",
    "application": False,
    "installable": True,
    "depends": [
        "sale_partner_sale_contact",
        "sale_project",
    ],
    "data": [
        "views/project_project_views.xml",
    ],
}
