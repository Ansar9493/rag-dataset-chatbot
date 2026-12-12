
import streamlit as st
from src.chatbot import DatasetChatbot


# Page configuration
st.set_page_config(
    page_title="RAG Dataset Chatbot",
    page_icon="🎓",
    layout="centered"
)

# Application heading
st.title("🎓 RAG-Based Dataset Chatbot")

st.write(
    "Ask questions about institutions, approved courses, "
    "locations and approved seats in the available dataset."
)

st.info(
    "Answers are based on the available institutional dataset. "
    "Information not found in the dataset cannot be provided."
)


# Initialize chatbot only once per application session
@st.cache_resource
def load_chatbot():
    return DatasetChatbot()


try:
    with st.spinner("Loading chatbot..."):
        chatbot = load_chatbot()

    st.success("Chatbot is ready!")

except Exception as error:
    st.error(f"Could not initialize chatbot: {error}")
    st.stop()


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept a new question
question = st.chat_input("Ask a question about the dataset...")

if question:
    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Generate chatbot answer
    with st.chat_message("assistant"):
        with st.spinner("Searching the dataset..."):
            try:
                result = chatbot.ask(question)
                answer = result["answer"]

                st.markdown(answer)

                # Display retrieved sources
                if result["sources"]:
                    with st.expander("View retrieved sources"):
                        for index, source in enumerate(
                            result["sources"], start=1
                        ):
                            st.write(f"Source {index}")
                            st.write(source["document"])
                            st.caption(
                                f"Similarity: {source['similarity']}"
                            )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as error:
                st.error(f"An error occurred: {error}")
