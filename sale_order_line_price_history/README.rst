
=============================
Sale order line price history
=============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:0e777abfd0b070820a56ec0f475af07fe61e7148b85089f567d12f618aeccc87
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Production%2FStable-green.png
    :alt: Production/Stable
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of Sales to allow you to see the
price history of a product from a sale order line and set one of these
old prices in the sale order line.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, you need to:

1. Go to System Parameters and configure the
   ``sale_order_line_price_history.order_line_limit`` parameter to limit
   the number of Sale Order Lines to show on the Wizard.
2. Go to *Sales -> Quotations* and select a Quotation. Default is 20
   lines.
3. Click on the new clock button in one of the sale order lines.
4. A pop-up will open and you will see the *price history* for the
   product of the sale order line and for the customer of the sale
   order.
5. You can select other customer or leave it empty to see the price
   history for all customers.
6. You can also set the price of one of the price history lines in the
   sale order line. To do that, you have to open the price history line
   desired and click the smart button named *Set price*.

Known issues / Roadmap
======================

- A backend tour would be nice to have.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
