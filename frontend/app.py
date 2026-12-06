import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="NexaDesk AI", page_icon="🛠️", layout="wide")
st.title("🛠️ NexaDesk AI")
st.caption("Agentic IT Helpdesk | Ask a question, get guided troubleshooting, track a support ticket.")

with st.sidebar:
    st.header("NexaDesk")
    st.write("AI-powered IT support assistant")
    create_ticket = st.toggle("Create a ticket for each request", value=True)
    st.info("Do not enter passwords, OTPs, API keys or other secrets.")
    if st.button("Check API connection"):
        try:
            r = requests.get(f"{API_URL}/health", timeout=5)
            st.success("API connected" if r.ok else "API unavailable")
        except requests.RequestException:
            st.error("Cannot reach backend API.")

tab_chat, tab_tickets = st.tabs(["💬 Support assistant", "🎫 Ticket dashboard"])

with tab_chat:
    if "messages" not in st.session_state:
        st.session_state.messages = []
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
    prompt = st.chat_input("Describe your IT issue...")
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            with st.spinner("Agents are analyzing your issue..."):
                try:
                    response = requests.post(
                        f"{API_URL}/api/chat",
                        json={"message": prompt, "create_ticket": create_ticket},
                        timeout=120,
                    )
                    response.raise_for_status()
                    data = response.json()
                    answer = data["answer"]
                    st.markdown(answer)
                    st.caption(
                        f"Category: {data['category']} · Priority: {data['priority']}"
                        + (f" · Ticket: #{data['ticket_id']}" if data.get("ticket_id") else "")
                    )
                    if data.get("escalated"):
                        st.warning("This issue has been flagged for human IT review.")
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                except requests.RequestException as exc:
                    error_message = f"Backend request failed: {exc}"
                    if exc.response is not None:
                        error_message += f"\n\nResponse: {exc.response.text}"
                    st.error(error_message)

with tab_tickets:
    st.subheader("Support tickets")
    if st.button("Refresh tickets"):
        st.rerun()
    try:
        response = requests.get(f"{API_URL}/api/tickets/", timeout=10)
        response.raise_for_status()
        tickets = response.json()
        if tickets:
            st.dataframe(tickets, use_container_width=True, hide_index=True)
            ids = [t["id"] for t in tickets]
            selected = st.selectbox("Select ticket", ids)
            status = st.selectbox("New status", ["Open", "In Progress", "Resolved", "Escalated"])
            resolution = st.text_area("Resolution notes (optional)")
            if st.button("Update ticket"):
                update = requests.patch(
                    f"{API_URL}/api/tickets/{selected}",
                    json={"status": status, "resolution": resolution or None},
                    timeout=10,
                )
                if update.ok:
                    st.success("Ticket updated.")
                    st.rerun()
                else:
                    st.error(update.text)
        else:
            st.info("No tickets yet. Submit an issue in the Support assistant tab.")
    except requests.RequestException as exc:
        st.error(f"Could not load tickets: {exc}")
