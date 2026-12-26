
=====================================
Sale Order Line Price Source Tracking
=====================================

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
