import streamlit as st
from src.analyzer import analyze_thread

st.set_page_config(page_title="AI Thread Analyzer", page_icon="🔍")

st.title("🔍 AI Thread Analyzer")
st.markdown("**Cybersecurity Threat Detection using AI**")
st.write("---")

# Text area for input
user_thread = st.text_area(
    " Enter thread/chat message to analyze:",
    height=150,
    placeholder="Example: Check out this link: http://suspicious-site.com..."
)

# Analyze button
if st.button("🔍 Analyze Thread", type="primary"):
    if user_thread.strip() == "":
        st.warning(" Please enter some text to analyze!")
    else:
        with st.spinner("🤖 AI is analyzing..."):
            result = analyze_thread(user_thread)
        
        st.write("---")
        
        if "error" in result:
            st.error(f" AI Error: {result['error']}")
        else:
            # Threat Level with color
            level = result["threat_level"].upper()
            if level == "HIGH":
                st.error(f" **Threat Level: {level}**")
            elif level == "MEDIUM":
                st.warning(f" **Threat Level: {level}**")
            else:
                st.success(f" **Threat Level: {level}**")
            
            # Category
            st.info(f" **Category:** {result['category']}")
            
            # IOCs
            iocs = result["iocs"]
            if iocs:
                st.code(", ".join(iocs), language="text")
            else:
                st.write(" **IOCs Found:** None")
            
            # Summary
            st.write(f" **Summary:** {result['summary']}")

# Sidebar info
st.sidebar.title("ℹ️ About")
st.sidebar.info("""
This tool uses AI to detect cybersecurity threats in forum threads, chat messages, and social media posts.

**Detects:**
- Phishing attempts
- Malware discussions
- Exploit codes
- Data leaks
- Scams
""")

st.sidebar.markdown("---")
st.sidebar.write("**Made with using Streamlit + Groq AI**")