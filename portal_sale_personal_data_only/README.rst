
==============================
Portal Sale Personal Data Only
==============================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:58611a346605daea5b5d6757bd14d4bd450fc857fdb4cc39e79d8b9b6d1d6f80
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

By default, portal users are allowed to see all the sale orders in which
a member of their organization are followers. That could cause a leaking
of documents between members and departments and of the organization
that should stay private.

This module restricts that behaviour so the portal users only see their
own documents.

**Table of contents**

.. contents::
   :local:

Usage
=====

1. Create some portal users belonging to the same company.
2. Place some orders for several of these users.
3. Log in with each portal user credential.
4. Only the sale orders belonging to the logged in user's partner or his
   descendants should be accessible.
5. Invoices associated to a partner's sale order will be visible as
   well.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
