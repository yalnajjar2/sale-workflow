
=====================================
Partner contact sale info propagation
=====================================

This module propagates the Salesperson from a company to its contacts.

Odoo already puts the *Salesperson* of the parent company on a contact
when the contact is created under it (or moved to it) and the contact
has no *Salesperson* of its own. This module completes that behavior:

- When the company changes its *Salesperson*, it fills with the same
  *Salesperson* all the contacts that don't have any or that have the
  previous *Salesperson* of the company. The change is propagated down
  the whole contacts hierarchy.
- Contacts having their own, different *Salesperson* are left untouched.

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module, if *Contacts* module is installed:

1. Go to *Contacts* and create a new contact with the Company radio
   button checked and a Salesperson selected in the *Sales & Purchases*
   tab.
2. Edit this record and add a new contact child in the *Contacts &
   Addresses* tab.
3. Open that child contact and you will see it has the same
   *Salesperson* as its parent company.
4. Change the *Salesperson* of the company and you will see that the
   child contact is updated with the new one.

Changelog
=========

19.0.1.0.0
----------

- The *Sales Team* propagation has been removed, as the ``team_id``
  field no longer exists in contacts since Odoo 18.0. The sales team of
  a sale order is now derived from its salesperson, so propagating the
  *Salesperson* is enough.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
