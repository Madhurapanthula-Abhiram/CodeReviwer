import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set up page configuration
st.set_page_config(
    page_title="CodeGuardian: AI Code Review",
    page_icon="⚡",
    layout="wide"
)

# Custom CSS with updated styling based on the HTML example
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

    /* Variables */
    :root {
        --primary: #6d28d9;
        --primary-hover: #7c3aed;
        --secondary: #10b981;
        --accent: #f97316;
        --dark: #111827;
        --darker: #0f172a;
        --light: #f3f4f6;
        --gray: #4b5563;
        --border: #2d3748;
    }

    /* Global Styling */
    body {
        background-color: var(--dark);
        color: var(--light);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        line-height: 1.6;
    }

    /* Animated Background */
    .stApp::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(160deg, var(--darker) 0%, var(--dark) 100%);
        background-image: radial-gradient(circle at 20% 80%, rgba(109, 40, 217, 0.15), transparent 20%),
                         radial-gradient(circle at 80% 10%, rgba(249, 115, 22, 0.1), transparent 20%);
        z-index: -1;
    }

    /* Header styling */
    h1, h2, h3, h4 {
        font-weight: 700;
    }

    h1 {
        font-size: 2.5rem;
        background: linear-gradient(90deg, #fff, #a5b4fc);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
        margin-bottom: 1.5rem;
    }

    h2 {
        font-size: 1.5rem;
        margin-bottom: 1rem;
    }

    h3 {
        font-size: 1.25rem;
        color: var(--accent);
        margin-bottom: 0.5rem;
    }

    /* Sidebar Styling */
    .css-1d391kg, .css-163ttbj, .css-1j6homm {
        background-color: var(--darker);
        border-right: 1px solid var(--border);
    }

    .sidebar .sidebar-content {
        background-color: var(--darker);
    }

    /* Code Input Area */
    .stTextArea textarea {
        background: linear-gradient(145deg, rgba(31, 41, 55, 0.4), rgba(17, 24, 39, 0.8));
        border: 1px solid var(--border) !important;
        border-radius: 0.5rem !important;
        color: var(--light) !important;
        font-family: 'Consolas', monospace;
        transition: all 0.3s ease;
    }

    .stTextArea textarea:focus {
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 2px rgba(109, 40, 217, 0.2) !important;
        transform: scale(1.01);
    }

    /* Selectbox styling */
    .stSelectbox {
        margin-bottom: 1rem;
    }
    
    .stSelectbox > div > div {
        background-color: rgba(31, 41, 55, 0.8) !important;
        border: 1px solid var(--border) !important;
        border-radius: 0.5rem !important;
        color: var(--light) !important;
    }

    .stSelectbox > div > div:hover {
        border-color: var(--primary) !important;
    }

    /* Button styling */
    .stButton > button {
        background-color: var(--accent) !important;
        color: white !important;
        border: none !important;
        border-radius: 0.5rem !important;
        padding: 0.75rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        display: inline-flex !important;
        align-items: center !important;
        justify-content: center !important;
        cursor: pointer !important;
        width: 100% !important;
    }

    .stButton > button:hover {
        background-color: #e76008 !important;
        transform: translateY(-3px) !important;
        box-shadow: 0 10px 15px -3px rgba(249, 115, 22, 0.3) !important;
    }

    /* Results card */
    .result-card {
        background: linear-gradient(145deg, rgba(31, 41, 55, 0.4), rgba(17, 24, 39, 0.8));
        border: 1px solid var(--border);
        border-radius: 1rem;
        padding: 1.5rem;
        margin-top: 2rem;
        transition: all 0.3s ease;
    }

    .result-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        border-color: var(--primary);
    }

    /* Features section */
    .feature-card {
        background: linear-gradient(145deg, rgba(31, 41, 55, 0.4), rgba(17, 24, 39, 0.8));
        border: 1px solid var(--border);
        border-radius: 1rem;
        padding: 1.5rem;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }

    .feature-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        border-color: var(--primary);
    }

    .feature-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background-color: rgba(109, 40, 217, 0.2);
        color: var(--primary);
        font-size: 1.5rem;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }

    .feature-card:hover .feature-icon {
        transform: scale(1.1) rotate(10deg);
        background-color: var(--primary);
        color: white;
    }

    /* Language Tag */
    .language-tag {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        background-color: var(--primary);
        color: white;
        border-radius: 1rem;
        font-size: 0.875rem;
        font-weight: 500;
        margin-bottom: 1rem;
    }

    /* Animation utilities */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .fade-in {
        animation: fadeIn 0.5s ease-out forwards;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }

    .floating {
        animation: float 6s ease-in-out infinite;
    }
</style>
""", unsafe_allow_html=True)

def analyze_code(code, language):
    """
    Analyze code using Together AI's API for comprehensive code review
    """
    # Retrieve API key from environment variable
    api_key = os.getenv("TOGETHER_AI_API_KEY")
    
    if not api_key:
        st.error("Error: Together AI API key not found in .env file")
        return None

    try:
        # Together AI API endpoint
        url = "https://api.together.xyz/v1/chat/completions"
        
        # Updated payload with a supported model from Together AI
        payload = {
            "model": "mistralai/Mixtral-8x7B-Instruct-v0.1",  # A supported model on Together AI
            "messages": [
                {
                    "role": "system", 
                    "content": "You are an expert code reviewer analyzing code for readability, performance, and best practices."
                },
                {
                    "role": "user", 
                    "content": f"Perform a detailed code review for this {language} code. Provide suggestions on:\n1. Code Readability\n2. Performance Optimization\n3. Security Vulnerabilities\n4. Best Practices\n\nCode:\n{code}"
                }
            ],
            "max_tokens": 1000,
            "temperature": 0.7
        }
        
        # Headers for authentication
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        # Make the API call
        response = requests.post(url, json=payload, headers=headers)
        
        # Check if the request was successful
        if response.status_code == 200:
            # Extract the analysis result
            result = response.json()
            return result['choices'][0]['message']['content']
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
            return f"API Error: {response.status_code} - {response.text}"

    except Exception as e:
        return f"Error in code analysis: {str(e)}"

def main():
    st.title("⚡ CodeGuardian: AI Code Review Assistant")
    
    # Check for API key presence
    api_key = os.getenv("TOGETHER_AI_API_KEY")
    if not api_key:
        st.error("Error: Together AI API key not found in .env file. Please set TOGETHER_AI_API_KEY in your .env file.")
        return

    # Expanded list of programming languages
    SUPPORTED_LANGUAGES = [
        "Python", 
        "JavaScript", 
        "Java", 
        "TypeScript", 
        "Rust", 
        "Go", 
        "C", 
        "C++", 
        "C#", 
        "PHP", 
        "Swift", 
        "Kotlin"
    ]

    # Animated sidebar for configuration
    with st.sidebar:
        st.header("🛠 Analysis Settings")
        language = st.selectbox(
            "Select Programming Language",
            SUPPORTED_LANGUAGES,
            key="language_select"
        )
        st.write("Choose your language for in-depth analysis")
    
    # Code input area with more modern styling
    st.header("📝 Enter Your Code")
    code_input = st.text_area(
        "Paste your code here", 
        height=300, 
        placeholder=f"Enter your {language} code for a comprehensive AI-powered review..."
    )
    
    # Analyze button with improved styling
    if st.button("🔍 Analyze Code", key="analyze_btn"):
        if code_input.strip():
            with st.spinner("⚙ Processing your code..."):
                analysis_results = analyze_code(code_input, language)
            
            if analysis_results:
                # Results display with improved styling
                st.markdown(f"""
                <div class="result-card">
                    <div class="language-tag">{language}</div>
                    <h3>Analysis Results</h3>
                    <hr style="border-color: var(--border); margin: 1rem 0;">
                    <div style="font-family: 'Consolas', monospace; white-space: pre-line; color: var(--light);">
                        {analysis_results}
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.error("Failed to retrieve code analysis. Please check your API key and try again.")
        else:
            st.warning("Please enter some code to analyze!")

    # Features section with cards
    st.markdown("## ✨ Key Features")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">🛡</div>
            <h3>Security Analysis</h3>
            <p>Detect potential security vulnerabilities in your code before they become exploits.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">⚡</div>
            <h3>Performance Boost</h3>
            <p>Identify bottlenecks and receive suggestions for improving code performance.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">📊</div>
            <h3>Best Practices</h3>
            <p>Get recommendations aligned with industry-standard coding techniques.</p>
        </div>
        """, unsafe_allow_html=True)

    # How it works section
    st.markdown("## 🚀 How It Works")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">1️⃣</div>
            <h3>Paste Your Code</h3>
            <p>Simply paste your code or upload a file for analysis.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">2️⃣</div>
            <h3>Select Language</h3>
            <p>Choose your programming language for accurate analysis.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-icon">3️⃣</div>
            <h3>Get Results</h3>
            <p>Receive detailed analysis and actionable recommendations.</p>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()