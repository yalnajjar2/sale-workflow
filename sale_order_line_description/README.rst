
===========================
Sale order line description
===========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:253874893a438c0b47f66d100430023a065c285e0972d7858185c1e37d94f3c7
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module sets to use only product's sale description field on the
sale order lines, instead of "Ref+Name+Sale Description".

**Table of contents**

.. contents::
   :local:

Configuration
=============

The user has to belong to group_use_product_description_per_so_line.
This is possible by selecting the related option in the following menu:

- *Sales > Configuration > Settings > Quotations & Orders*

Usage
=====

1. Go to **Sales > Configuration > Settings > Quotations & Orders** and
   check "Allow using only the product sale description on the sales
   order lines"\* to use only product sale description on the sales
   order lines.
2. Go to **Setting > Users & Companies > Users** and check you have
   checked the "Use only product purchase description on order lines"
   access right for your user.
3. Add or modify a sale description to any of your products.
4. Create a sale order and add a sale order line with this product and
   check out that now sale order line description only contains the sale
   description you entered.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
