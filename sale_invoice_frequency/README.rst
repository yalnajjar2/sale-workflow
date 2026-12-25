
======================
Sale Invoice Frequency
======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:322e84a4295cc83cbc01986baa93fc4139941503c97ac8bc8156fbf93fd56308
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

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
