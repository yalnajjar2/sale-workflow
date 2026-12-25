
==============================
Sale Order Line Delivery State
==============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:c9fe1bae6bf7cc2ebace6af339bc00d46b662fb8d8072d4ea1672363ef5020d2
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This odoo module add delivery state on the sale order line. It is based
on the module sale_delivery_state, which adds the field at sale order
level.

Delivery state is computed based on qty_delivered field on sale order
line.

The state of the sale order line can be forced to fully delivered in
case some quantities were cancelled by the customer and you consider you
have nothing more to deliver.

Sale order lines can have products or services, as long as the field
qty_delivered is set, it will trigger the computation of delivery state.

This module also works with delivery.carrier fees that are added as a
sale order line. Thoses line are special as they will never be
considered delivered. Delivery fees lines are ignored in the computation
of the delivery state.

**Table of contents**

.. contents::
   :local:


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
