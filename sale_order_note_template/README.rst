
==========================================
Sale Orders Terms and conditions Templates
==========================================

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
