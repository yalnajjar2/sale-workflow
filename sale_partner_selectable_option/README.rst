
==============================
Sale Partner Selectable Option
==============================

This module limits the partners to be selected in the sales orders
according to the "Selectable in orders" field.

**Table of contents**

.. contents::
   :local:

Configuration
=============

The "Selectable in sale orders" field is set to True by default. To
change this default to False, adjust the system parameter
'sale_partner_selectable_option.default_sale_selectable' by setting it
to "0".

Usage
=====

To use this module, you need to:

1. Go to **Contacts > Contacts**
2. Create a record and uncheck the "Selectable in orders" box on the
   Sales part of the "Sales & Purchases" tab.
3. Go to **Sales > Orders > Quotations**
4. Create a record and the previously created partner will not appear in
   the Customer field.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
