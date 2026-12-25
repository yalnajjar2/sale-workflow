
=====================================
Partner contact sale info propagation
=====================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:d5543f470b86f873a61b5621e990ffbc78794131b52b2b41055c24192c644338
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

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
