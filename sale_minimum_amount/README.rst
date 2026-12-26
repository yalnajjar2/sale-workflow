
===================
Sale Minimum Amount
===================

This module enforces a minimum untaxed Sale Order amount per customer by
automatically applying a Sale Approval Block Reason when the amount is
below the configured threshold.

**Table of contents**

.. contents::
   :local:

Usage
=====

If the untaxed amount of a Sale Order is below the configured minimum,
the order is automatically blocked and cannot be confirmed until the
approval block is released or the amount exceeds the minimum.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
