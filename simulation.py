
def calculate_risk(registered, failures, expected_network):
    risk = 0

    if not registered:
        risk += 40

    if not expected_network:
        risk += 30

    risk += min(failures * 10, 50)

    return risk


def authenticate(method, user_valid, otp_valid,
                 certificate, registered, failures,
                 expected_network):

    risk = calculate_risk(
        registered,
        failures,
        expected_network
    )

    device_valid = certificate == "Valid"

    if method == "Password + OTP":
        decision = (
            "ALLOW" if user_valid and otp_valid
            else "DENY"
        )

    elif method == "FIDO2/WebAuthn":
        decision = "ALLOW" if user_valid else "DENY"

    elif method == "mTLS":
        decision = "ALLOW" if device_valid else "DENY"

    elif method == "Combined Framework":

        if not user_valid or not device_valid:
            decision = "DENY"

        elif risk >= 60:
            decision = "DENY"

        elif risk >= 30:
            decision = "STEP-UP"

        else:
            decision = "ALLOW"

    else:
        raise ValueError("Unknown authentication method")

    return decision, risk

