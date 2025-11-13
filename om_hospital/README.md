# Hospital Management System (om_hospital)

A comprehensive Hospital Management System module for Odoo 17.

## Overview

This module provides a complete solution for managing hospital operations including patient records, doctor management, appointments, and more.

## Features

### Core Modules

1. **Patient Management**
   - Patient registration with personal details
   - Age and date of birth tracking
   - Contact information management
   - Patient tagging system
   - Appointment history
   - Mail threading for communication

2. **Doctor Management**
   - Doctor profiles with specialization
   - License number tracking
   - Contact details (phone and email)
   - Active/inactive status
   - Appointment tracking

3. **Appointment System**
   - Appointment scheduling with date and time
   - Sequential reference numbers (HP00001, HP00002, etc.)
   - Appointment lifecycle management:
     - Draft
     - Confirmed
     - Ongoing
     - Done
     - Cancelled
   - Appointment lines for products/services
   - Notes and tracking

4. **Patient Tags**
   - Categorization system for patients
   - Many-to-many relationship
   - Sequence ordering

5. **Appointment Lines**
   - Link products/services to appointments
   - Quantity tracking
   - Cascade deletion with appointments

## Security

The module implements a comprehensive security model with four user groups:

- **Admin**: Full access to all modules
- **Receptionist**: Manage appointments and view patients
- **Doctor**: Access to doctor-specific features and tags
- **Patient**: Limited read access to patient records

## Technical Details

### Dependencies
- base
- mail
- product
- contacts
- account

### Models
- `hospital.patient`: Patient master data
- `hospital.doctor`: Doctor information
- `hospital.appointment`: Appointment records
- `hospital.appointment.line`: Appointment line items
- `patient.tag`: Patient categorization

### Reports
- Patient Card Report
- Doctor Card Report

## Installation

1. Copy the `om_hospital` folder to your Odoo addons directory
2. Update the addons list in Odoo
3. Install the "Hospital Management System" module from the Apps menu

## Configuration

1. Go to Settings > Users & Companies > Groups
2. Assign appropriate Hospital groups to users
3. Configure sequences if needed (Apps > Technical > Sequences)

## Usage

### Creating a Patient
1. Navigate to HMS > Receptionist > Patient
2. Click "Create"
3. Fill in patient details
4. Save the record

### Scheduling an Appointment
1. Navigate to HMS > Receptionist > Appointments
2. Click "Create"
3. Select patient and doctor
4. Set date and time
5. Add appointment lines if needed
6. Click "Confirm" to confirm the appointment

### Managing Doctors
1. Navigate to HMS > Admin > Doctor (or HMS > Doctor for doctors)
2. Create or edit doctor profiles
3. Set specialization and license information

## Author

**Khizer Hayat Depaal**

## License

LGPL-3

## Version

17.0.1.1
