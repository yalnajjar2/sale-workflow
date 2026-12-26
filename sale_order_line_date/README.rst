
====================
Sale Order Line Date
====================

This module adds a commitment date to each sale order line and propagate
it to stock moves and pickings. The commitment date of the wholesale
order is computed based on each sale order line date and the sale order
shipping policy. It can't be modified.

**Table of contents**

.. contents::
   :local:

Usage
=====

Create a Quotation or a Sales Order and it fills the requested date in
the sale order line

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
