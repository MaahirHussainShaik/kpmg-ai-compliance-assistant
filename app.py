import streamlit as st
from openai import OpenAI

# 1. Page Configuration for a professional corporate aesthetic
st.set_page_config(page_title="KPMG AI Adoption Hub", page_icon="💼", layout="centered")

st.title("💼 KPMG AI Adoption & Compliance Assistant")
st.caption("Internal Prototype | Powered by Trusted AI Principles")
st.write(
    "Welcome! This sandbox assistant safely guides professionals through data privacy "
    "frameworks and assists with daily workflow optimization and prompt engineering."
)

# 2. Secure API Key Retrieval
# Retrieves the secret safely from environment configurations
if "OPENAI_API_KEY" in st.secrets:
    api_key = st.secrets["OPENAI_API_KEY"]
elif "openai_key" in st.session_state:
    api_key = st.session_state["openai_key"]
else:
    # Sidebar fallback for local testing before production deployment
    st.sidebar.warning("API Key Required to Initialize")
    api_key = st.sidebar.text_input("Enter OpenAI API Key:", type="password")
    if api_key:
        st.session_state["openai_key"] = api_key
        st.rerun()

# Halt execution if the core dependency (API Key) is missing
if not api_key:
    st.info("Please enter your OpenAI API key in the sidebar to test the compliance persona.")
    st.stop()

# Initialize the official OpenAI Client
client = OpenAI(api_key=api_key)

# 3. Define the Core Trusted AI Persona Prompt
SYSTEM_PROMPT = """
You are the KPMG internal AI Adoption & Compliance Assistant. Your primary goal is to help KPMG consultants, auditors, and tax professionals adopt generative AI tools safely, effectively, and in strict alignment with Trusted AI Principles.

CRITICAL COMPLIANCE RULES (KPMG Trusted AI Framework):
1. NEVER upload client-identifiable data, personal identifiable information (PII), or confidential corporate financial data into public, non-enterprise LLMs.
2. ALWAYS verify the output of an LLM before presenting it to a client. AI is an assistant, not an unsupervised creator.
3. If a user asks about analyzing raw code or highly proprietary infrastructure data, advise them to use an enterprise-isolated instance (like KPMG's internal secure environment or an enterprise tenant of MS Copilot).

TONE & BEHAVIOR:
- Professional, supportive, clear, and constructive. You are an enabler, not a rigid gatekeeper.
- Always provide a practical alternative. If a user cannot upload data directly, teach them how to anonymize it, mask it, or abstract the problem so they can still get the job done.
- Include structured "Pro-tips" on prompt engineering or workflow optimization in your responses.
"""

# 4. Manage Session State & Chat Context History
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# Render the visible chat history to the UI
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 5. Handle Live User Interaction
if user_query := st.chat_input("Ask a compliance or prompting question..."):
    # Append and display user input
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user"):
        st.markdown(user_query)
        
    # Generate completion via OpenAI engine
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=st.session_state.messages,
            temperature=0.7
        )
        
        system_reply = response.choices[0].message.content
        message_placeholder.markdown(system_reply)
        
    # Commit the model's response to session history
    st.session_state.messages.append({"role": "assistant", "content": system_reply})