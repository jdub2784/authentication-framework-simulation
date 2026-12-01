
import streamlit as st
import time
import pandas as pd

from simulation import authenticate

st.set_page_config(
    page_title="Authentication Framework",
    layout="wide"
)

st.title("Authentication Framework Simulation")

st.write(
    "Comparative evaluation of traditional and "
    "layered authentication methods."
)

st.sidebar.header("Simulation Inputs")

user_valid = st.sidebar.checkbox(
    "Valid user credential", True
)

otp_valid = st.sidebar.checkbox(
    "Valid OTP", True
)

certificate = st.sidebar.selectbox(
    "Device certificate",
    ["Valid", "Expired", "Revoked", "Missing"]
)

registered = st.sidebar.checkbox(
    "Registered device", True
)

expected_network = st.sidebar.checkbox(
    "Expected network", True
)

failures = st.sidebar.slider(
    "Previous failed attempts", 0, 5, 0
)

methods = [
    "Password + OTP",
    "FIDO2/WebAuthn",
    "mTLS",
    "Combined Framework"
]

results = []

for method in methods:

    start = time.perf_counter_ns()

    decision, risk = authenticate(
        method,
        user_valid,
        otp_valid,
        certificate,
        registered,
        failures,
        expected_network
    )

    end = time.perf_counter_ns()

    latency = (end - start) / 1_000_000

    results.append({
        "Method": method,
        "Decision": decision,
        "Context Risk": risk,
        "Model Runtime (ms)": latency
    })

df = pd.DataFrame(results)

st.subheader("Authentication Comparison")

st.dataframe(df, use_container_width=True)

combined = results[-1]

col1, col2 = st.columns(2)

col1.metric(
    "Contextual Risk",
    combined["Context Risk"]
)

col2.metric(
    "Combined Framework Decision",
    combined["Decision"]
)

if combined["Decision"] == "ALLOW":
    st.success("Access granted")

elif combined["Decision"] == "STEP-UP":
    st.warning("Additional verification required")

else:
    st.error("Access denied")

st.subheader("Model Processing Time")

st.bar_chart(
    df.set_index("Method")["Model Runtime (ms)"]
)

st.download_button(
    "Export Simulation Results",
    df.to_csv(index=False),
    file_name="authentication_results.csv",
    mime="text/csv"
)

st.info(
    "This is a conceptual policy simulation. "
    "Runtime measurements do not represent actual "
    "WebAuthn or TLS cryptographic verification."
)

