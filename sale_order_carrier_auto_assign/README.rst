
==============================
Sale Order Carrier Auto Assign
==============================

This module assigns automatically delivery carrier on sale order create
or confirmation.

You may also have a look at the module delivery_auto_refresh in
delivery-carrier repository that assigns the carrier on creation and
automatically refresh the cost line while editing the sales quotation.

**Table of contents**

.. contents::
   :local:

Configuration
=============

#. Go to *Settings > Sales > Shipping*.

- Enable on creation: only the carrier will be set when changing
  partner.
- Enable on confirmation: the carrier and delivery line will be set.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
