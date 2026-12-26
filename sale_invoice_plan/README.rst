
==================
Sales Invoice Plan
==================

By standard feature, user can gradually create partial invoices, one by
one. This module add ability to create invoices based on the predefined
invoice plan, either all at once, or one by one. The plan support both
advance invoice and installment invoices.

**Table of contents**

.. contents::
   :local:

Installation
============

Just install this module, and the sales order will have new option "Use
Invoice Plan"

Usage
=====

- Create new sales quotation as per normal process
- Select option "Use Invoice Plan", a new Invoice Plan tab will appear
- Click on "=> Create Invoice Plan" link to open invoice planning wizard
- Do plan for number of installment and/or advance, start date and
  interval
- Double check that each advance/installment has correct plan percentage
- After confirm sales order, now we have new option to "Create Invoice
  by Plan"
- User can create only next invoice, or create all the rest invoices at
  the same time

Changelog
=========

15.0.1.1.0 (2022-05-10)
-----------------------

- remove dependency on stock

12.0.1.0.0 (2019-03-08)
-----------------------

- Start of the history

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
