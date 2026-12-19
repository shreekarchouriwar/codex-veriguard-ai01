"""VeriGuard AI – TruthEngine

Main Streamlit frontend entry point.
Tagline: "Verify Before You Trust."

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import streamlit as st

from ui import (
    analytics,
    dashboard,
    evidence,
    history,
    review,
    settings,
    upload,
    verify,
)
from ui.components import (
    APP_NAME,
    APP_SUBNAME,
    init_session_state,
    inject_global_css,
    render_footer,
    render_sidebar,
)

# Must be the first Streamlit command executed on every run.
st.set_page_config(
    page_title=f"{APP_NAME} – {APP_SUBNAME}",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

PAGE_ROUTER = {
    "Dashboard": dashboard.render,
    "Document Library": upload.render,
    "Verify Claims": verify.render,
    "Evidence Explorer": evidence.render,
    "Review Center": review.render,
    "Verification History": history.render,
    "Analytics": analytics.render,
    "Settings": settings.render,
}


def main() -> None:
    """Initialize state, apply theme CSS, render sidebar navigation, and route active page."""
    init_session_state()
    inject_global_css()

    active_page = render_sidebar()
    page_fn = PAGE_ROUTER.get(active_page, dashboard.render)
    page_fn()
    render_footer()


if __name__ == "__main__":
    main()
