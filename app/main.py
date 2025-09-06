import streamlit as st
import pyperclip
from langchain_community.document_loaders import WebBaseLoader

from chains import Chain
from portfolio import Portfolio
from utils import clean_text

# function to extract data from websites
def extract_web_content(url):
    loader = WebBaseLoader([url])
    data = clean_text(loader.load().pop().page_content)
    return data


#function to generate mail based on tone
def generate_mail(llm,portfolio,data,tone,purpose,key_points):

    jobs = llm.extract_job(data)
    for job in jobs:
        skills = job.get('skills',[])
        links = portfolio.query_links(skills)
        email = llm.tone_mail(job,links,tone,purpose,key_points)
    return email


def create_streamlit_app(llm,portfolio,clean_text):
    st.set_page_config(
    page_title="0° Degree Mailer Pro",
    page_icon="✉️",
    layout="wide",
    initial_sidebar_state="expanded"
    )

    # Custom CSS for enhanced styling with beautiful header and footer
    st.markdown("""
    <style>
    /* Main header styling */
    .main-header {
        font-size: 3.5rem;
        color: #ffffff;
        text-align: center;
        padding: 2rem;
        margin-bottom: 2rem;
        background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb2d);
        border-radius: 10px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
        text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
    }
    
    /* Sub header styling */
    .sub-header {
        font-size: 1.8rem;
        color: #2c3e50;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid #1f77b4;
    }
    
    /* Generated email styling */
    .generated-email {
        background-color: #f8f9fa;
        color:black;
        padding: 25px;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
        margin-top: 20px;
        white-space: pre-wrap;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
        font-family: 'Georgia', serif;
        line-height: 1.6;
    }
    
    /* Button styling */
    .stButton button {
        background: linear-gradient(to right, #1a2a6c, #b21f1f);
        color: white;
        font-weight: bold;
        border-radius: 8px;
        padding: 0.8rem 1.5rem;
        width: 100%;
        border: none;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0, 0, 0, 0.15);
    }
    
    /* Info box styling */
    .info-box {
        background: linear-gradient(to right, #e8f4fc, #d1e9ff);
        padding: 20px;
        border-radius: 10px;
        margin-bottom: 25px;
        border-left: 5px solid #1f77b4;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.05);
    }
    
    /* URL input styling */
    .stTextInput input {
        border-radius: 8px;
        padding: 12px;
        border: 2px solid #ddd;
        transition: border 0.3s ease;
    }
    
    .stTextInput input:focus {
        border: 2px solid #1a2a6c;
        box-shadow: 0 0 5px rgba(26, 42, 108, 0.5);
    }
    
    /* Footer styling */
    .footer {
        background: linear-gradient(135deg, #1a2a6c, #b21f1f);
        color: white;
        text-align: center;
        padding: 1.5rem;
        border-radius: 10px;
        margin-top: 3rem;
        box-shadow: 0 -4px 10px rgba(0, 0, 0, 0.1);
    }
    
    /* Footer links */
    .footer a {
        color: #fdbb2d;
        text-decoration: none;
        margin: 0 10px;
        transition: color 0.3s ease;
    }
    
    .footer a:hover {
        color: #ffffff;
        text-decoration: underline;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(to bottom, #f8f9fa, #e9ecef);
    }
    </style>
    """, unsafe_allow_html=True)

    # Create a beautiful header
    st.markdown("""
    <div class="main-header">
        <div>✉️ Cold Mail Generator Pro</div>
        <div style="font-size: 1.2rem; margin-top: 0.5rem;">Craft Perfect Outreach Emails in Seconds</div>
    </div>
    """, unsafe_allow_html=True)

    # App description
    st.markdown("""
    <div class="info-box">
        <p style="font-size: 1.1rem; margin: 0;color:black;">Generate professional cold emails by simply providing a website URL. Our AI will analyze the website and create a personalized outreach message that gets responses.</p>
    </div>
    """, unsafe_allow_html=True)

    # Initialize session state variables
    if 'email_generated' not in st.session_state:
        st.session_state.email_generated = False
    if 'email_content' not in st.session_state:
        st.session_state.email_content = ""
    if 'generate_clicked' not in st.session_state:
        st.session_state.generate_clicked = False

    # url_input = st.text_input("Enter a URL:", value="https://ibmglobal.avature.net/en_US/careers/JobDetail?jobId=48629&source=WEB_Search_INDIA")
    # submit_button = st.button("🚀 Generate Cold Email", use_container_width=True)

    # if submit_button:
    #     with st.spinner('Analyzing job posting and drafting email...'):
    #         try:
    #             loader = WebBaseLoader([url_input])
    #             data = clean_text(loader.load().pop().page_content)
    #             portfolio.load_portfolio()
    #             jobs = llm.extract_job(data)

    #             st.subheader("Generated Email Draft:")
    #             for job in jobs:
    #                 skills = job.get('skills',[])
    #                 links = portfolio.query_links(skills)
    #                 email = llm.write_mail(job,links)
    #                 st.code(email, language='markdown')
    #         except Exception as e:
    #             st.error(f"An error Occured: {e}")

    # # Footer
    # st.markdown("<div class='footer'>Made with ❤️ by Ankush Yadav</div>", unsafe_allow_html=True)

    # Create two columns for layout
    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown('<div class="sub-header">Enter Website Details</div>', unsafe_allow_html=True)
        url = st.text_input("", placeholder="https://example.com", label_visibility="collapsed")
        
        st.markdown("### Email Configuration")
        
        col1a, col1b = st.columns(2)
        
        with col1a:
            st.markdown("**Email Tone**")
            tone = st.radio("", ("Professional", "Friendly", "Formal"), label_visibility="collapsed")
        
        with col1b:
            st.markdown("**Email Purpose**")
            purpose = st.selectbox("", ("Internship", "Full time", "Freelancing"), label_visibility="collapsed")
        
        st.markdown("**Key Points to Include**")
        key_points = st.text_area("", placeholder="Mention specific products, services, or aspects you want to highlight...", height=100, label_visibility="collapsed")
        
        generate_button = st.button("Generate Cold Email")

    with col2:
        st.markdown('<div class="sub-header">Generated Email</div>', unsafe_allow_html=True)
        email_display = st.empty()
        
        if st.session_state.email_generated:
            email_display.markdown(f'<div class="generated-email">{st.session_state.email_content}</div>', unsafe_allow_html=True)
            
            col2a, col2b, col2c = st.columns(3)
            with col2a:
                st.download_button(
                    label="📥 Download Email",
                    data=st.session_state.email_content,
                    file_name="cold_email.txt",
                    mime="text/plain"
                )
            with col2b:
                if st.button("🔄 Generate Again"):
                    st.session_state.email_generated = False
                    st.session_state.generate_clicked = True
                    st.rerun()
            with col2c:
                if st.button("📋 Copy to Clipboard"):
                    pyperclip.copy(st.session_state.email_content)
                    st.write("📋 Email copied to clipboard!")
        else:
            email_display.info("Your generated email will appear here after you provide a URL and click the generate button.")
    
    if generate_button:
        st.session_state.generate_clicked = True

    if st.session_state.generate_clicked:
        if not url:
            st.error("Please enter a website URL")
        else:
            with st.spinner("Analyzing website and generating email..."):
                # Extract website content
                website_content = extract_web_content(url)
                portfolio.load_portfolio()
    
                if website_content:
                    # Generate email
                    email = generate_mail(llm,portfolio,website_content, tone, purpose, key_points)
                    
                    # Update session state
                    st.session_state.email_generated = True
                    st.session_state.generate_clicked = False
                    st.session_state.email_content = email
                    
                    # Rerun to update the display
                    st.rerun()
    
    # Add some tips in the sidebar
    with st.sidebar:
        st.markdown("## 💡 Tips for Effective Cold Emails")
        st.markdown("""
        - **Personalize**: Always mention something specific about the recipient's company
        - **Keep it concise**: Get to the point quickly (3-4 short paragraphs max)
        - **Clear call-to-action**: Make it easy for them to respond
        - **Follow up**: Don't be discouraged if you don't get a response right away
        - **Test subject lines**: The subject is the first thing they'll see
        - **Add value**: Focus on how you can help them, not just what you want
        """)
        
        st.markdown("## 🛠️ How It Works")
        st.markdown("""
        1. Enter the website URL of the company you want to contact
        2. Select the tone that fits your relationship
        3. Choose the purpose of your email
        4. Add any specific points you want to include
        5. Click 'Generate Cold Email'
        6. Review and customize the generated email
        7. Copy or download to use in your outreach
        """)
        
        st.markdown("## 📊 Email Performance")
        st.markdown("""
        - **Open Rate**: 25-40% (with good subject lines)
        - **Response Rate**: 5-15% (with personalized emails)
        - **Best Send Times**: Tuesday-Thursday, 9-11 AM
        """)

    # Create a beautiful footer
    st.markdown("""
    <div class="footer">
        <div style="font-size: 1.2rem; font-weight: bold; margin-bottom: 0.5rem;">0° Degree Mailer Pro</div>
        <div style="margin-bottom: 1rem;">Craft perfect outreach emails that get responses</div>
        <div style="margin-top: 1rem;">© 2025 0° Degree Mailer Pro. All rights reserved. ~ Ankush Yadav</div>
    </div>
    """, unsafe_allow_html=True)








if __name__ =="__main__":
    chain = Chain()
    portfolio = Portfolio()
    st.set_page_config(layout="wide", page_title="Cold Email Generator", page_icon="📧")
    create_streamlit_app(chain,portfolio,clean_text)