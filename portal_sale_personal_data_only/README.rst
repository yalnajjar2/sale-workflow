
==============================
Portal Sale Personal Data Only
==============================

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
