import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

st.set_page_config(
    page_title="Loan Guidance Chatbox",
    page_icon="💰"
)

st.title("Loan Guidance AI Chatbox")
st.write("This is an AI Loan Guidance Chatbox, this bot will be useful")

st.write("Ask anything related to loans")

question = st.text_area(
    "Enter Your Loan Question"
)

if st.button("Ask AI"):
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3

    )

    prompt = ChatPromptTemplate.from_template(
        """
        You are a Loan Guidance Expert.
        Your job is to answer ONLY loan-related questions.

        Topics include:
        - Loan Eligibility
        - Personal Loans
        - Home Loans
        - Education Loans
        - Vehicle Loans
        - Business Loans
        - Interest Rates
        - EMI Calculation
        - Loan Repayment
        - Credit Score
        - Loan Documents
        - Government Loan Schemes

        If the user asks anything outside loan guidance,
        reply:

        "Sorry, I only answer loan-related questions."

        Question:
        {question}

        Provide:
        1. Simple Explanation
        2. Step-by-step guidance
        3. Best Practices
        4. Precautions if needed
        """
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "question": question
        }
    )

    st.success(response.content)