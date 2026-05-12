import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="AI Agent Platform",
    layout="wide"
)

st.title("AI Agent Platform")

tab1, tab2, tab3 = st.tabs(
    [
        "RAG",
        "Search",
        "Upload"
    ]
)

with tab1:

    st.subheader("RAG Question")

    query = st.text_input(
        "Введите вопрос"
    )

    if st.button("Получить ответ"):

        try:

            response = requests.post(
                f"{API_URL}/query",
                json={
                    "query": query
                },
                timeout=120
            )

            st.json(response.json())

        except Exception as e:

            st.error(str(e))


with tab2:

    st.subheader("Semantic Search")

    search_query = st.text_input(
        "Поиск"
    )

    if st.button("Искать"):

        try:

            response = requests.post(
                f"{API_URL}/search",
                json={
                    "query": search_query
                },
                timeout=120
            )

            st.json(response.json())

        except Exception as e:

            st.error(str(e))


with tab3:

    st.subheader("Upload TXT")

    uploaded_file = st.file_uploader(
        "Выберите TXT",
        type=["txt"]
    )

    if uploaded_file is not None:

        if st.button("Загрузить"):

            try:

                files = {
                    "file": (
                        uploaded_file.name,
                        uploaded_file.getvalue(),
                        "text/plain"
                    )
                }

                response = requests.post(
                    f"{API_URL}/upload_document",
                    files=files,
                    timeout=120
                )

                st.json(response.json())

            except Exception as e:

                st.error(str(e))