import streamlit as st

from src.data_loader import load_financial_data
from src.chatbot_logic import PREDEFINED_QUERIES, bot_response, get_companies
from src.ui_components import (
    init_session_state,
    render_header,
    clear_chat_button,
    render_chat_history,
    render_predefined_query_buttons,
    message_box_and_send_button,
    add_message
)

DATA_FILE = "gfc_task1_financials_with_analysis.xlsx"

def main():
    st.set_page_config(page_title="Financial Chatbot", page_icon="💬", layout="centered")

    init_session_state()

    if "clear_draft" not in st.session_state:
        st.session_state["clear_draft"] = False

    if st.session_state["clear_draft"]:
        st.session_state["draft"] = ""
        st.session_state["clear_draft"] = False

    df = load_financial_data(DATA_FILE)
    companies = get_companies(df)

    company = render_header(companies)
    clear_chat_button()

    st.divider()
    render_chat_history()

    st.divider()
    render_predefined_query_buttons(PREDEFINED_QUERIES)

    st.divider()
    user_text, send_clicked = message_box_and_send_button()

    if send_clicked and user_text.strip():
        query = user_text.strip()
        add_message("user", query)
        reply = bot_response(df, query, company)
        add_message("assistant", reply)

        st.session_state["clear_draft"] = True
        st.rerun()

if __name__ == "__main__":
    main()
