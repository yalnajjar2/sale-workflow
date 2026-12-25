
=================
Sales product set
=================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:353dc78b7ee5cf74122b265094f4e990cb91c4bd35f203442706ecc5085ce477
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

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
