import os
from dotenv import load_dotenv
from youtube_transcript_api import YouTubeTranscriptApi
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import (
    RunnableParallel,
    RunnableLambda,
    RunnablePassthrough
)
from langchain_core.output_parsers import StrOutputParser
from urllib.parse import urlparse, parse_qs

load_dotenv()


def extract_video_id(url):
    if "youtu.be" in url:
        return url.split("/")[-1]

    parsed = urlparse(url)
    return parse_qs(parsed.query)["v"][0]


def format_docs(docs):
    return "\n\n".join(
        doc.page_content
        for doc in docs
    )


def get_rag_chain(url):

    video_id = extract_video_id(url)

    db_path = f"db/{video_id}"

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Load Existing FAISS
    if os.path.exists(db_path):

        vector_store = FAISS.load_local(
            db_path,
            embedding_model,
            allow_dangerous_deserialization=True
        )

    else:

        # Transcript Fetch
        api = YouTubeTranscriptApi()

        transcript = api.fetch(
            video_id,
            languages=["en", "hi"]
        )

        text = " ".join(
            chunk.text
            for chunk in transcript
        )

        # Chunking
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1200,
            chunk_overlap=200
        )

        chunks = splitter.create_documents([text])

        # Vector Store
        vector_store = FAISS.from_documents(
            chunks,
            embedding_model
        )

        os.makedirs("db", exist_ok=True)

        vector_store.save_local(db_path)

    retriever = vector_store.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k": 10,
            "fetch_k": 10
        }
    )

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3
    )

    prompt = PromptTemplate(
    template="""
You are an expert YouTube video assistant.

Use the transcript context below to answer the question.

Instructions:
- Give detailed and informative answers.
- Explain in English unless the user asks for another language.
- Summarize and organize information when needed.
- If the user asks for notes, provide structured notes with headings and bullet points.
- If the user asks for a summary, provide a detailed summary.
- Do not simply copy transcript sentences.
- Use multiple relevant points from the context.

If the answer is not available in the context, say:
"I couldn't find that information in the video."

Context:
{context}

Question:
{question}

Detailed Answer:
""",
    input_variables=["context", "question"]
)
    parallel = RunnableParallel(
        context=retriever | RunnableLambda(format_docs),
        question=RunnablePassthrough()
    )

    parser = StrOutputParser()

    main_chain = (
        parallel
        | prompt
        | llm
        | parser
    )

    return main_chain