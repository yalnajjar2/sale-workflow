
==========================
Product customer info sale
==========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:6b71214fed1ceeb369fcd7561dcdce51a7658f095a5a2f9d8a66b4377c1c6dba
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

Based on product_customerinfo, this module loads in every sale order the
customer code defined in the product and allows use the product codes
and product name configured in each products in sale orders.

If you use Advanced price rules with formulas to define your pricing,
and choose that the price should be calculated from the partner prices
in the product form, the quantity in the sales order will be proposed
from the minimum quantity defined in the customerinfo.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, you need:

- Go to product and configure *Partner product name* and *Partner
  product code* for each selected customer.

|image1|

- When add order lines in sale quotation for a customer that has an
  specific name and code in the product, you can search that product
  with that customer name or code. Then, this values will be displayed
  in product description.

|image2|

|image3|

- If product does not have a configuration for customer selected,
  product will be search by its default code.

|image4|

|image5|


Known issues / Roadmap
======================

- Putting a minimum qty in a pricelist rule means the system will use
  the option 'list price' instead of any option you chose.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
