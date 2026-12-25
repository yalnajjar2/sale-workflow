
====================================
Sale Partner Sale Contact on Project
====================================

.. 
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! changes will be overwritten.                   !!
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
   !! source digest: sha256:b0cbf6e92de0f8b0961f32c58c7827158aa1ab350139cc0a8d12785912bd25da
   !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

.. |badge1| image:: https://img.shields.io/badge/maturity-Beta-yellow.png
    :alt: Beta
.. |badge2| image:: https://img.shields.io/badge/license-LGPL--3-blue.png
    :target: http://www.gnu.org/licenses/lgpl-3.0-standalone.html
    :alt: License: LGPL-3
.. image:: https://img.shields.io/badge/weblate-Translate%20me-F47D42.png
    :alt: Translate me on Weblate

|badge1| |badge2|

This module extends **Sale Partner Sale Contact** to propagate the sale
contact field to projects.

When a sale order with a sale contact creates a project (via service
products), the contact person is automatically propagated to the
project. This ensures the same named commercial contact (procurement
manager, project lead, etc.) visible on the sale order and its invoices
is also recorded on the resulting project, without affecting project or
task addresses.

This allows you to:

- Track the contact person for each project
- Maintain consistency between sale orders and related projects
- Display the sale contact on project forms

**Table of contents**

.. contents::
   :local:

Usage
=====

To use this module:

1. Install both **Sale Partner Sale Contact** and **Sale Partner Sale
   Contact on Project**
2. Create a sale order with a customer that has child contacts
3. Select a **Sale Contact** from the customer's child contacts
4. Add a service product configured to create a project or task
5. Confirm the sale order
6. The created project will automatically have the same sale contact
7. You can also manually set or change the sale contact on any project
   form

The sale contact field is visible on the project form, right after the
customer field.

**Auto-switch behavior**: If you select a contact person in the customer
field and that person has a parent company, the system will
automatically:

- Set the customer field to the parent company
- Set the sale contact field to the person you selected

This behavior only applies when the restriction modules
(\*_partner_id_company_only) are not installed.


Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
