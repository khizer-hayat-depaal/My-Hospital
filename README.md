# My-Hospital

A comprehensive Hospital Management System module for Odoo 17.

## Overview

This repository contains the `om_hospital` module - a complete hospital management solution for Odoo 17 that handles patient records, doctor management, appointments, and reporting.

## Module Structure

```
om_hospital/
├── models/              # Business logic and data models
│   ├── patient.py      # Patient management
│   ├── doctor.py       # Doctor profiles
│   ├── appointment.py  # Appointment scheduling
│   ├── appointment_line.py
│   └── patient_tag.py
├── views/              # User interface definitions
├── security/           # Access rights and rules
├── data/              # Default data and sequences
├── report/            # Report templates
└── static/            # Images and assets

## Key Features

- Patient registration and management
- Doctor profiles with specializations
- Appointment scheduling with workflow
- Multi-user access with role-based security
- Patient and doctor reports
- Mail integration for communication

## Installation

1. Clone this repository to your Odoo addons directory
2. Update the addons list: `odoo-bin -u all -d your_database`
3. Install from Apps menu in Odoo

## Documentation

See `om_hospital/README.md` for detailed module documentation.

## Author

Khizer Hayat Depaal

## License

LGPL-3
