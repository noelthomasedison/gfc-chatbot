import streamlit as st

def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "draft" not in st.session_state:
        st.session_state.draft = ""

def render_header(companies: list[str]):
    st.title("💬 Financial Chatbot (Prototype)")
    st.caption("Rule-based chatbot using Task 1 analysed 10-K data.")
    company = st.selectbox(
        "Select company",
        companies,
        format_func=lambda x: x.title(),
        key="company_selectbox_main"
    )
    return company


def clear_chat_button():
    if st.button("🧹 Clear chat", key="clear_chat_btn"):
        st.session_state["messages"] = []
        st.session_state["clear_draft"] = True 
        st.rerun()


def render_chat_history():
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

def render_predefined_query_buttons(predefined_queries: list[str]):
    st.subheader("Predefined queries")
    for q in predefined_queries:
        if st.button(q, use_container_width=True):
            st.session_state.draft = q 

def message_box_and_send_button():
    user_text = st.text_input(
        "Message",
        key="draft",
        placeholder="Click a predefined query above, or type here..."
    )
    send = st.button("Send")
    return user_text, send

def add_message(role: str, content: str):
    st.session_state.messages.append({"role": role, "content": content})
