
==========================================
Sale Orders Terms and conditions Templates
==========================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:3fd6718401bbb8ef61da30a0f015bb5776e2c771ec0d4694846e70153cdc3bcb
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module add sale terms and conditions templates and change existing
terms and conditions (sale_order.note) field type from Text to Html.

Users will be able to select *terms and conditions template* to fulfill
*terms and conditions* likes in mail composer users can configure their
template using jinja2.

------------------------------------------------------------------------------------------------------------------------------

  is for managing comments not terms, it would probably see as mess for
  users to mixed terms and comments.
  depends on
  comments are forwards to generated invoices, here we don't really
  display sales terms on final invoices
  at the time writing do not support template engine

**Table of contents**

.. contents::
   :local:

Known issues / Roadmap
======================

- add a post_init_hook and / or a uninstall_hook to handle correctly the
  conversion (Text <--> Html).
- support qweb report templating engine


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
