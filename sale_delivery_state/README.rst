
===================
Sale delivery State
===================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:0b0fbbe9c02ae459cab951115c07606be226fc2253b346e1d5a57590e42ced46
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This odoo module add delivery state on the sale order.

Delivery state is computed based on qty_delivered field on sale order
lines.

This is usefull for other modules to provide the state of delivery. The
state of the sale order can be forced to fully delivered in case some
quantities were cancelled by the customer and you consider you have
nothing more to deliver.

Sale order lines can have products or services, as long as the field
qty_delivered is set, it will trigger the computation of delivery state.

Sale order lines with the Skip Delivery State field set to True will be
ignored when computing the delivery state. This field is automatically
set depending on the field Sales > Configuration > Quotations & Orders >
Skip Service products for Sale Delivery State. If set to True, the field
Skip Delivery State in sale order lines containing service products will
be automatically set to True, but it can manually changed.

This module also works with delivery.carrier fees that are added as a
sale order line. Thoses line are special as they will never be
considered delivered. Delivery fees lines are ignored in the computation
of the delivery state.

When the 'sale_stock' module is installed, the glue module
'sale_stock_delivery_state' should also be installed; this module is
designed to override the compute method of the delivery status field
from 'sale_stock'.

**Table of contents**

.. contents::
   :local:

Configuration
=============

#. Go to *Sales > Configuration > Quotations & Orders*. #. Check the
Skip Service products for Sale Delivery State checkbox to automatically
set the field Skip Delivery State in sale order lines to True when the
line contains a service product.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
