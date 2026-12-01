# Authentication Framework Simulation

## Research Objective

This project evaluates a proposed layered authentication framework combining FIDO2/WebAuthn, mutual TLS, and risk-based authentication.

## Authentication Configurations

- Password and one-time password
- FIDO2/WebAuthn
- Mutual TLS
- Combined authentication framework

## Features

- Interactive authentication dashboard
- User and device verification models
- Rule-based contextual risk assessment
- Allow, step-up, and deny decisions
- Comparative model runtime measurements
- CSV results export

## Installation

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Research Limitations

This simulation represents authentication policy decisions rather than implementing complete cryptographic protocols. Actual WebAuthn and mTLS verification, enterprise scalability, and the proposed 50 ms verification target require additional laboratory testing.
