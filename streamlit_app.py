import streamlit as st
from core.csp_fetcher import fetch_headers
from core.csp_parser import parse_csp
from core.payloads import get_payloads
from core.exploit_tester import test_payload
from core.nonce_analyzer import check_nonce_reuse
from core.risk_engine import calculate_risk

st.set_page_config(page_title="CSP Sentinel", layout="wide")

st.title("🔐 CSP Sentinel - Exploit Validator")
st.write("Validate whether a website's Content Security Policy actually blocks real attack simulations.")

url = st.text_input("Enter Target URL (include https://)")

if st.button("Run Scan"):

    if not url.startswith("http"):
        st.error("Please enter a valid URL starting with http or https.")
    else:
        with st.spinner("Launching browser and testing CSP..."):

            headers = fetch_headers(url)
            csp = headers.get("Content-Security-Policy")

            directives = parse_csp(csp)
            payloads = get_payloads()
            results = {}

            for name, payload in payloads.items():
                results[name] = test_payload(url, payload)

            nonce_data = check_nonce_reuse(url, fetch_headers)
            risk = calculate_risk(results, nonce_data)

        st.subheader("📜 CSP Header")
        if csp:
            st.code(csp)
        else:
            st.warning("No CSP header found.")

        st.subheader("🧨 Exploit Test Results")
        for key, value in results.items():
            if "error" in value:
                st.error(f"{key}: {value['error']}")
            else:
                if value["executed"]:
                    st.error(f"{key} → EXECUTED ❌ (CSP failed)")
                else:
                    st.success(f"{key} → BLOCKED ✅ (CSP working)")

        st.subheader("🔎 Nonce Analysis")
        if nonce_data.get("nonce"):
            st.write("Nonce Found:", nonce_data["nonce"])
            if nonce_data.get("reused"):
                st.error("Nonce is reused across requests ❌")
            else:
                st.success("Nonce appears unique per request ✅")
        else:
            st.info("No nonce found in CSP.")

        st.subheader("⚠ Risk Assessment")

        st.metric("Risk Score", f"{risk['score']} / {risk['max_score']}")
        st.write(f"Risk Percentage: {risk['percentage']}%")
        st.write("Risk Level:", risk["level"])

        # Visual progress bar
        st.progress(int(risk["percentage"]) / 100)
