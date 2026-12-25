
============================
Sale Order Line Smart Button
============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:4d4d80dbe54a92677fa9dbf0e8365ead3e8007be56dd9ad75b090d16b87011d7
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a smart button on the Sale Order form giving quick
access to a dedicated, searchable list of its order lines.

On large sale orders it can be hard to find a specific product line by
scrolling through the "Order Lines" notebook page. This module opens a
dedicated list/search view of the order's lines (excluding sections and
notes) so users can filter/search by product, customer or status, and
adapt prices, quantities, UoM, discount, etc. directly from that list.

Editability of the fields mimics the standard Sale Order form: fields
are readonly according to the same conditions used on
``sale.order.views`` (``product_updatable``, ``product_uom_readonly``,
``qty_invoiced``, ``is_downpayment``), and the whole line becomes
readonly once its order is cancelled or locked, matching the top-level
``readonly="state == 'cancel' or locked"`` gate applied to the order
lines on the sale order form itself. The ``sale.order.line`` model
already enforces this server-side when an order is locked, this module
only makes the view consistent with that behavior.

**Table of contents**

.. contents::
   :local:

Usage
=====

#. Open a Sale Order. #. Click the "Order Lines" smart button in the
button box. #. Search/filter/group the lines as needed, and edit prices,
quantities, UoM, etc. where the order's state allows it.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
