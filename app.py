import streamlit as st
import subprocess
import sys

st.title("Xvfb Cloud Diagnostic")

if st.button("Run browser test"):
    try:
        result = subprocess.run(
            ["xvfb-run", "-a", sys.executable,
             "browser_test.py"],
            capture_output=True,
            text=True,
            timeout=90
        )

        st.code(result.stdout + result.stderr)

        if result.returncode == 0:
            st.success("Xvfb test passed!")
        else:
            st.error("Xvfb test failed.")
    except Exception as e:
        st.error(str(e))
