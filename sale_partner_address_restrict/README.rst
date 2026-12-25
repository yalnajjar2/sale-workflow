
=============================
Sale Partner Address Restrict
=============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:3d31580e313027df28d382ef9f3393dee8f63afff830ad19dc739801e8f700e7
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module restricts the addresses to be used in the sales order form
to only addresses of the selected customer.

When managing dropship delivery addresses, a delivery address needs to
be created for the buyer main contact. You can then mark the checkbox
'Dropship Address' on the delivery address to prevent the buyer main
contact name to be displayed as part of the delivery address name.

**Table of contents**

.. contents::
   :local:

Configuration
=============

- Go to Sales > Configuration > Settings > Quotation & Orders > Sale
  Partner Address Restriction
- Check the box if you want to restrict available partners for Delivery
  and Invoicing addresses to partners that belong to the selected
  Customer.

If you are managing dropship delivery addresses, you can mark the
checkbox 'Dropship Address' in the addresses to prevent the parent
contact name to be displayed.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
