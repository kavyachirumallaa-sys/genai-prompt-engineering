import streamlit as st
import chromadb

st.set_page_config(
    page_title="AI Study Notes Search",
    page_icon="🔍"
)

try:
    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection(name="study_notes")

except Exception as e:
    st.error(f"Unable to load the database: {e}")
    st.info("Run day12.py to index your notes first.")
    st.stop()
st.title("🔍 AI Study Notes Search")

st.write("Search your study notes using semantic search.")

total_chunks = collection.count()

st.metric("Indexed chunks", total_chunks)

if total_chunks == 0:
    st.warning("No indexed documents found.")
    st.stop()

query = st.text_input("Enter your question")

if total_chunks == 1:
    top_k = 1
else:
    top_k = st.slider(
        "Number of results",
        min_value=1,
        max_value=total_chunks,
        value=min(3, total_chunks)
    )

if st.button("Search"):

    if query.strip():

        results = collection.query(
            query_texts=[query.strip()],
            n_results=top_k
        )

        ids = results["ids"][0]
        documents = results["documents"][0]
        distances = results["distances"][0]
        metadatas = results["metadatas"][0]

        st.success(f"Found {len(ids)} results")

        for i in range(len(ids)):

            with st.container(border=True):

                st.subheader(f"Result {i + 1}")

                st.write(documents[i])

                st.caption(f"ID: {ids[i]}")

                st.caption(
                    f"Source: {metadatas[i]['source']}"
                )

                st.caption(
                    f"Chunk index: {metadatas[i]['chunk_index']}"
                )

                st.caption(
                    f"Distance: {distances[i]:.4f}"
                )

    else:
        st.warning("Please enter a question.")