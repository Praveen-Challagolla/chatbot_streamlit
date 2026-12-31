import streamlit as st
#from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

st.set_page_config(
    page_title="My Chatbot", 
    page_icon="💬"
    )

#load_dotenv()
llm = init_chat_model("groq:openai/gpt-oss-20b")
SYSTEM_PROMPT = "You are a helpful assistant. Keep your answers short and concise."



# -------------Sidebar-------------
# Sidebar
with st.sidebar:
    st.title("💬 My Chatbot")
    if st.button("Clear Chat"):
        st.session_state.messages = [("system", SYSTEM_PROMPT)]
       
    

st.markdown("""
    <h1 style='text-align: center; font-size: 2.2rem; font-weight: 600;'>
        How Can I Help You Today?
    </h1>
""", unsafe_allow_html=True)

# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = [("system", SYSTEM_PROMPT)]

# show chat messages from history on app rerun
for role, text in st.session_state.messages[1:]:
    with st.chat_message(role):
        st.markdown(text)

user_input = st.chat_input("Type your message here...")

if user_input:
    # Display user message in chat message container
    st.session_state.messages.append(("user", user_input))
    with st.chat_message("user"):
        st.markdown(user_input)

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        #reply = llm.invoke(st.session_state.messages).text
        #st.markdown(reply)

        stream = llm.stream(st.session_state.messages)
        reply = st.write_stream(chunk.text for chunk in stream)
    
    st.session_state.messages.append(("assistant", reply))
        