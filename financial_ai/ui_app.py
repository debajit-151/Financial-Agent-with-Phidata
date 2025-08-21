import streamlit as st
from financial_agent import financial_agent

# Streamlit app config
st.set_page_config(page_title="📈 Financial AI Agent", page_icon="💹", layout="wide")

st.title("💹 Financial AI Agent")
st.markdown("Ask any financial analysis questions (e.g., _Analyze Tesla stock over 5 years_)")

# Input
user_input = st.text_input("💬 Enter your query", placeholder="Analyze Tesla stock performance")

if st.button("Analyze") and user_input.strip():
    with st.spinner("Analyzing..."):
        try:
            response = financial_agent.run(user_input)

            # Show raw response (optional for debugging)
            # st.json(response.model_dump())  # Uncomment to debug full structure

            st.markdown("### 🧠 Agent Response:")

            # ✅ Use response.content
            if hasattr(response, "content") and isinstance(response.content, str):
                paragraphs = response.content.strip().split('\n\n')
                for para in paragraphs:
                    st.markdown(para.strip(), unsafe_allow_html=True)
            else:
                st.warning("⚠️ Could not find valid text content in response.")
        except Exception as e:
            st.error(f"❌ Error while running agent: {e}")

st.markdown("---")
st.caption("Powered by Gemini | Built with Phidata + Streamlit")
