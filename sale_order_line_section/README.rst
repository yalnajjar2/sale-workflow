
=======================
sale_order_line_section
=======================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:69e346de42c7a6ed6a71a8ace6f0d8db77e4a109766bb5bce79b71ad1266c39a
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-AGPL--3-blue.png
    :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
    :alt: License: AGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module adds a stored Section field on sale order lines.

In standard Odoo, the relation between a line and its section is only
implicit: a line belongs to the nearest previous section according to
the order sequence. This is inconvenient for domains, grouping,
reporting, or custom business logic because there is no direct field to
use.

With this module, each non-section sale order line is linked to its
nearest previous section line.

Typical use cases include:

- grouping sale order lines by section in tree views, exports, or
  reports;
- filtering all lines that belong to a given section without recomputing
  the relation from the sequence;

**Table of contents**

.. contents::
   :local:


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
