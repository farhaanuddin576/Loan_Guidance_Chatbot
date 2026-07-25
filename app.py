import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# -------------------------
# Page Config
# -------------------------
st.set_page_config(
    page_title="Loan Guidance AI",
    page_icon="💰",
    layout="wide"
)

# -------------------------
# Custom CSS
# -------------------------
st.markdown("""
<style>

.main{
    background-color:#F5F8FC;
}

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

.title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#0F4C81;
}

.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:30px;
}

.stButton>button{
    width:100%;
    height:55px;
    border-radius:12px;
    font-size:20px;
    font-weight:bold;
    background:#0F4C81;
    color:white;
    border:none;
}

.stButton>button:hover{
    background:#0C3A63;
}

.response-box{
    background:#ffffff;
    padding:20px;
    border-radius:12px;
    border-left:8px solid #0F4C81;
    box-shadow:0px 3px 10px rgba(0,0,0,0.15);
}

</style>
""", unsafe_allow_html=True)

# -------------------------
# Sidebar
# -------------------------
with st.sidebar:

    st.title("💰 Loan Guidance AI")

    st.write("### Features")

    st.success("✔ Personal Loans")
    st.success("✔ Home Loans")
    st.success("✔ Vehicle Loans")
    st.success("✔ Education Loans")
    st.success("✔ Business Loans")
    st.success("✔ EMI Guidance")
    st.success("✔ Credit Score")
    st.success("✔ Government Schemes")

    st.divider()

    st.info(
        "This AI assistant answers only loan-related questions."
    )

# -------------------------
# Header
# -------------------------
st.markdown(
    "<div class='title'>💰 Loan Guidance AI Chatbot</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Your Personal AI Assistant for Loan Guidance</div>",
    unsafe_allow_html=True
)

st.divider()

# -------------------------
# Layout
# -------------------------

left, right = st.columns([2,1])

with left:

    question = st.text_area(
        "💬 Ask your loan question",
        placeholder="Example: Am I eligible for a home loan with a salary of ₹40,000?"
    )

    if st.button("🤖 Ask AI"):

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
reply only:

"Sorry, I only answer loan-related questions."

Question:
{question}

Provide:

1. Simple Explanation

2. Step-by-step Guidance

3. Best Practices

4. Precautions if needed
"""
        )

        chain = prompt | llm

        with st.spinner("🤖 AI is analysing your question..."):

            response = chain.invoke(
                {
                    "question": question
                }
            )

        st.markdown("## 💬 AI Response")

        st.markdown(
            f"""
<div class="response-box">

{response.content}

</div>
""",
            unsafe_allow_html=True
        )

with right:

    st.subheader("📌 Popular Questions")

    st.info("🏠 How can I get a home loan?")

    st.info("💳 Minimum credit score for a personal loan?")

    st.info("🚗 Vehicle loan eligibility?")

    st.info("🎓 Education loan documents?")

    st.info("💼 Business loan requirements?")

    st.divider()

    st.metric("AI Model", "Llama 3.1")

    st.metric("Response Type", "Loan Guidance")

    st.metric("Availability", "24 × 7")
