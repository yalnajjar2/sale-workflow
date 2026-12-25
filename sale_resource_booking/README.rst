
======================
Sell resource bookings
======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:2483156b285513705283140ff6432b1abd3a02aa23881357ae0598fbd95475d4
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends the functionality of sale and resource bookings to
support creating pending resource bookings automatically when confirming
a sale order and to allow you to generate those sale orders easily from
a resource booking type.

**Table of contents**

.. contents::
   :local:

Installation
============

To have a nice UI to manage quotations and sales orders, install
``sale_management``. However, this is not strictly required.

Configuration
=============

To enjoy all features from this module, you need these permissions:

- Sales / User: Own Documents Only
- Resource Booking / User

Usage
=====

To quote one resource booking quickly, you need to:

1. Go to *Resource bookings > Types* and pick one.
2. Click *Quote*.
3. Fill the values from that wizard.
4. Click on *Generate quotation*.

In the wizard, one of the things you need to indicate is the product.
With this module, products can be linked to resource booking types (and,
optionally, combinations). When such product is sold and the sale order
is confirmed, a new booking is created automatically (in pending state).

If you need to pre-create those pending bookings when the quotation is
not yet confirmed, you can also do that with the *Sync bookings* button
in the quotation form.

A booking can only be confirmed if its sale order is confirmed, when
there is one.

To create one of such products:

1. Install ``sale_management``.
2. Go to *Sales > Products > Products*.
3. Create one.
4. Go to the *Sales* tab.
5. Under *Resource Bookings*, select one *Booking type*.
6. Optionally, select a *Resource combination* to be assigned by
   default.

When you confirm a quotation that includes some products related to
resource booking types, you will see a wizard that will help you update
quickly those bookings' values, and invite requesters to schedule them.
If you skip it, you can do it later with the bookings just created.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
