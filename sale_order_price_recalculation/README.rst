
===================================
Price recalculation in sales orders
===================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:7bc387a6f34174481b664caab3e72b331dd395cfb62a3c7c15f2e7691030e71d
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds 2 buttons on sale orders (below sale order lines) that:

- Recalculates the prices of the order lines that contain a product in
  them.
- Reset product descriptions from current product information.

It is launched manually as a button to get the user to decide if they
want to recalculate prices when the pricelist is changed or, after
duplicating a sale order, wether to update sales information or not.

**Table of contents**

.. contents::
   :local:

Installation
============

You need to install sale_management module for accessing the needed
menus.

Usage
=====

Inside a sale order, you can click on "Recalculate prices" to launch a
recalculation of all the prices of the lines, losing previous custom
prices.

The second "Reset descriptions" will get descriptions from products,
losing custom descriptions.

|Sale order price recalculation|

.. |Sale order price recalculation| image:: https://raw.githubusercontent.com/sale_order_price_recalculation/static/description/sale_order_price_recalculation.drawio.png

Known issues / Roadmap
======================

- In a sale order with lot of lines, the recalculation may slow down,
  because sale general data (amount untaxed, amount taxed...) are
  recalculated for each line.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
