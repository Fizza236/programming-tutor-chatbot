import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

st.set_page_config(
    page_title="💻 Programming Tutor Chatbot",
    page_icon="👨‍💻"
)

st.title("👨‍💻 Programming Tutor Chatbot")

st.write("🎉 Welcome to the AI Programming Tutor!")
st.write("💻 Ask programming questions and get instant answers.")
st.write("📚 Learn with explanations, examples, and tips.")
st.write("🚀 Enter your question below to begin.")

question = st.text_area(
    "✍️ Enter Your Programming Question"
)

if st.button("🤖 Ask AI"):

    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.3
    )

    prompt = ChatPromptTemplate.from_template(
        """
You are a Programming Tutor.

Your job is to answer ONLY programming-related questions.

Topics include:
- Python
- C Programming
- C++
- Java
- Data Structures
- Algorithms
- DBMS
- SQL
- OOP Concepts
- HTML
- CSS
- JavaScript
- Web Development
- Debugging
- Coding Problems

If the user asks anything outside programming, reply:

"❌ Sorry, I only answer Programming related Questions."

Question:
{question}

Provide:
1. 📖 Simple Explanation
2. 💻 Example Code
3. 🔍 Step-by-Step Explanation
4. ✅ Best Practices
5. ⚠️ Common Mistakes to Avoid

Keep the answer easy to understand for students.
"""
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "question": question
        }
    )

    st.success(response.content)