
=========================
Sale Partner Sale Contact
=========================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:0aae2d6ce11cca1646ba81755e570e871bb25ce4f74ac92f44b085ae8ad7828f
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a **Sale Contact** field to quotations, sale orders,
and invoices.

**Key concept — keep the company as customer, name the person who drives
the deal**

In standard Odoo, ``partner_id`` is the commercial/legal counterpart of
the document: it drives the fiscal position, pricelist, payment terms,
receivable account and the invoice/shipping addresses. While it *can*
technically hold a child contact, using it to store the "contact person"
forces an individual into a field that is meant to represent the
invoiced/contracted entity — polluting analytic accounting and
reporting.

This module addresses a *different need*: tracking a named **commercial
contact person** (e.g. procurement manager, project lead, key account
contact) who is the day-to-day point of contact for a deal, **while
keeping the company as the commercial entity** in ``partner_id``. That
person travels consistently across the sale order, its invoices, and
(with the companion module) any generated projects — something
``partner_id`` cannot guarantee, since each document computes its own
``partner_id``.

Billing and shipping addresses remain independent and unaffected.

This distinction is also fully **compatible with B2C**: when the
customer is an individual without child contacts, the field simply
remains empty and the ordinary Odoo workflow is unchanged.

The sale contact field allows you to:

- Select a specific contact person for a sale order or quotation
- Automatically propagate the contact from sale order to generated
  invoices
- Display the contact person on PDF reports (quotations, orders,
  invoices)

The contact must be a child contact (person) of the selected customer.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure the module:

1. Go to **Settings > Sales > Quotations & Orders**
2. Enable/disable **Display sale contact on reports**
3. This option is enabled by default
4. When enabled, the sale contact will appear on PDF reports for sale
   orders and invoices

Usage
=====

To use this module, follow these steps:

1. Go to *Settings > Sales > Quotations & Orders*
2. Enable the **Display sale contact on reports** option to show the
   sale contact on PDF reports (enabled by default)
3. Go to *Sales > Orders > Quotations* or *Sales > Orders > Orders*
4. Create or open a sale order
5. After selecting a customer, you can select a **Sale Contact** from
   the customer's child contacts
6. If the configuration option is enabled, the sale contact will appear
   on the printed quotation/order PDF
7. When you create an invoice from the sale order, the sale contact will
   be automatically copied to the invoice
8. If the configuration option is enabled, the sale contact will also
   appear on the printed invoice PDF

**Note**: Only contacts that are people (not companies) and are direct
children of the selected customer will be available for selection.

**Auto-switch behavior**: If you select a contact person in the customer
field and that person has a parent company, the system will
automatically:

- Set the customer field to the parent company
- Set the sale contact field to the person you selected

This behavior only applies when the restriction modules
(\*_partner_id_company_only) are not installed.

**Portal access**: Portal users can always see the quotations and orders
on which they are the sale contact in *My Account > Quotations / Sales
Orders* (read-only), in addition to the documents they can already see
through the standard portal access rules.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
