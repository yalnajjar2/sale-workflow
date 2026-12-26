
=================
Sales product set
=================

A **product set** is a list of products which end customers aren't
aware, this list is defined by sales manager.

This module aims to load a product set in a sales order though a wizard.
The product set is a list of products and quantities that gets inserted
as separate sales order lines.

After a *product set* is added to the sales order, each line can be
updated or removed as any other sales order lines.

**Table of contents**

.. contents::
   :local:

Usage
=====

- Define a *product set* as sales manager:

  - choose products
  - for each product, define a quantity.
  - for each product (if Discounts setting is active), define a discount
    or leave default value
  - Sort *set* lines, this order will be the default when added into the
    quotation

- Then you can remove or update added lines as any other sales order
  lines.

|Sale order|

.. |Sale order| image:: https://raw.githubusercontent.com/sale_product_set/static/description/sale_order.png

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
