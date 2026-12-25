
=================================
Portal Sale Confirm Require Login
=================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:c201f6e06b6f52386b9b97245949be78877e28d59accb43fd37ef783a807f785
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module enforces authentication when accessing quotations or sale
orders from the portal, optionally depending on the module
configuration, and requires the partner information to be completed
before the order can be confirmed, signed, or paid.

**Table of contents**

.. contents::
   :local:

Configuration
=============

To configure this module, go to **Sales > Configuration > Settings** and
review the **Require login to access portal sale documents** option
under **Quotations & Orders**.

This option is disabled by default.

- Enabled: public users must log in before accessing quotations or sale
  orders from portal links.
- Disabled: public users can access those documents from portal links,
  but authentication is still required to confirm, sign, or pay them.

Usage
=====

1. Send a quotation to the customer or share the portal link containing
   the access token.
2. When the customer opens the quotation from the portal:

   - If the customer is not logged in and a portal user already exists
     for the related partner, they are redirected to the login page.
   - If the customer is not logged in and no portal user exists yet,
     they are redirected to the signup page using a secure signup token.

3. After logging in or completing the signup process, the customer is
   redirected back to the quotation in the portal.
4. Before the quotation can be accepted, signed, or paid, the system
   checks that the partner linked to the sale order has all required
   information completed.
5. If required partner information is missing, the customer is prompted
   to complete it before continuing.
6. Once authentication and partner information requirements are
   satisfied, the standard Odoo confirmation, signature, and payment
   flow proceeds normally.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
