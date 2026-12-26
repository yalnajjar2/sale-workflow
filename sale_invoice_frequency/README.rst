
======================
Sale Invoice Frequency
======================

This module extends the functionality of sales to support group by
Invoicing frequency and to allow you to choose the right orders to
invoice based on the frequency defined on the customer. On the partner,
Invoicing frequency field is propagated to its children when changed.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, you need to:

1. Go to *Sales/Configuration/Invoicing frequency* and create your
   custom frequencies.
2. Set these frequencies in the customer form *Sales* tab.
3. When a sale is created, the Invoicing frequency of the field
   ``partner_id`` is propagated.
4. An user can change Invoicing frequency on sales and customers if has
   group ``account.group_account_invoice``.
5. You can change Invoicing frequency on a sale on the *Other
   information* tab without changing the customer frequency.
6. When you want to invoice, group sales by Invoicing frequency and
   invoice it.
7. You can create a CRON for each frequency to automate invoicing
   action.

Known issues / Roadmap
======================

- Add an automation to auto-invoice orders. Now must be done grouping
  orders by invoicing frequency and invoice them manually.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
