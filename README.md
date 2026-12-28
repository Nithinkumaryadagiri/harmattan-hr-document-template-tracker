# Harmattan HR Document Template Tracker

> Synthetic learning project. Built with synthetic data only to learn HR operations workflows. No real employee, payroll or company data is used, and this is not production HR software.

## Purpose

Tracks contracts, amendments, certificates, internship agreements and departure documents by status, owner, country and deadline, with template version control.

## Run

```bash
python3 main.py
make test
```

## Design

```mermaid
flowchart LR
    A[Synthetic HR input] --> B[Validation and rules]
    B --> C[Prioritised actions]
    C --> D[Dashboard or tracker output]
    B --> E[Audit notes]
```

## Notes

- Confidentiality first, outputs use identifiers and categories rather than sensitive detail.
- Rules are explicit and testable, so HR, Legal, Finance and Talent Acquisition reviewers can challenge them.
- Designed to complement Google Sheets and no code automation, not to replace an HRIS.
