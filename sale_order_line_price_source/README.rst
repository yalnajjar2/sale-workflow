
=====================================
Sale Order Line Price Source Tracking
=====================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:a85c0d2dd3d648dbb3df8b935ed97acff6cd082c75b604924482ac7af9f5ce70
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module tracks from where each sale order line unit price comes
from.

It extends ``sale.order.line`` with: - ``price_source`` (``pricelist``,
``product``, ``manual``) - ``price_source_pricelist_item_id`` (the
applied ``product.pricelist.item`` when source is ``pricelist``)

Price source is computed from core pricing behavior, including
manual-price detection based on ``technical_price_unit`` versus
``price_unit``.

**Table of contents**

.. contents::
   :local:

Usage
=====

Use sale order lines as usual.

The module automatically updates provenance on line creation, pricing
recalculation, and relevant line writes. Open a sale order line to
inspect the source fields.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
