import streamlit as st
from urllib.parse import urlparse, parse_qs

from rag_backend import get_rag_chain


def extract_video_id(url):
    if "youtu.be" in url:
        return url.split("/")[-1]

    parsed = urlparse(url)
    return parse_qs(parsed.query)["v"][0]


st.set_page_config(
    page_title="YouTube RAG Chatbot",
    page_icon="📺",
    layout="wide"
)

st.title("📺 YouTube RAG Chatbot")
st.caption(
    "Paste a YouTube video URL and ask questions about it."
)

# Session State

if "main_chain" not in st.session_state:
    st.session_state.main_chain = None

if "current_url" not in st.session_state:
    st.session_state.current_url = ""

if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar

with st.sidebar:

    st.header("Settings")

    if st.button("🗑 Clear Chat"):
        st.session_state.messages = []

    st.markdown("---")

    st.markdown(
        """
### Features

✅ Chat with YouTube Videos

✅ Persistent FAISS Storage

✅ Summary Generator

✅ MCQ Generator

✅ Fast Retrieval
"""
    )


# URL Input

url_input = st.text_input(
    "Paste YouTube URL",
    placeholder="https://www.youtube.com/watch?v=..."
)

# Build RAG

if (
    url_input
    and url_input != st.session_state.current_url
):

    with st.spinner(
        "Fetching transcript and building knowledge base..."
    ):

        try:

            st.session_state.main_chain = get_rag_chain(
                url_input
            )

            st.session_state.current_url = url_input

            st.session_state.messages = []

            video_id = extract_video_id(
                url_input
            )

            st.image(
                f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg",
                use_container_width=True
            )

            st.success(
                "Video indexed successfully!"
            )

        except Exception as e:

            st.error(
                f"Error: {e}"
            )

# Main Chat

if st.session_state.main_chain:

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "📝 Generate Summary"
        ):

            with st.spinner(
                "Generating summary..."
            ):

                summary = (
                    st.session_state.main_chain.invoke(
                        "Give detailed summary of the video."
                    )
                )

                st.write(summary)

    with col2:

        if st.button(
            "❓ Generate MCQs"
        ):

            with st.spinner(
                "Generating MCQs..."
            ):

                mcqs = (
                    st.session_state.main_chain.invoke(
                        "Generate 10 MCQs from this video with answers."
                    )
                )

                st.write(mcqs)

    # Chat History

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.markdown(
                message["content"]
            )

    # Chat Input

    if user_question := st.chat_input(
        "Ask anything about the video..."
    ):

        with st.chat_message("user"):

            st.markdown(
                user_question
            )

        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_question
            }
        )

        with st.chat_message(
            "assistant"
        ):

            with st.spinner(
                "Thinking..."
            ):

                try:

                    response = (
                        st.session_state.main_chain.invoke(
                            user_question
                        )
                    )

                    st.markdown(
                        response
                    )

                    st.session_state.messages.append(
                        {
                            "role": "assistant",
                            "content": response
                        }
                    )

                except Exception as e:

                    st.error(
                        str(e)
                    )