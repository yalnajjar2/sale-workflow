
======================
Sale Partner Primeship
======================

This module introduces a membership concept called "primeship" for
partners.

Primeship functions as a straightforward, user-friendly membership
system that activates automatically when a sale order containing a
primeship activation product is confirmed. The membership duration is
customizable and defined in months.

The system automatically deactivates the primeship when the specified
duration expires. Users can easily verify a customer's active primeship
status and implement conditional actions based on this membership state.

Key features:

- Simple membership management for partners
- Automatic activation through sales orders
- Configurable duration in months
- Automatic expiration handling
- Easy status verification for conditional business logic

**Table of contents**

.. contents::
   :local:

Usage
=====

To configure a product that activates primeship upon sale order
confirmation:

- Edit the desired product and set its type to "Service"
- Navigate to the "Sales" tab in the product form
- Enable the "Activates primeship" checkbox
- Define the primeship duration (in months)

|image1|

You can easily view a customer's current primeship status directly from
their partner record:

|image2|

Clicking on the primeship status widget will redirect you to a detailed
list view showing all primeship records for that specific customer:

|image3|

This interface allows you to track membership history, expiration dates,
and manage customer primeship records efficiently.

Developer
=========

Yahya alnajjar <y.alnajjar@outlook.sa>
