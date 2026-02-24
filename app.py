import streamlit as st
import json
import os
from pathlib import Path
import pandas as pd
from typing import List, Dict, Optional
import time

# Page configuration
st.set_page_config(
    page_title="LibraryOcean - Research Intelligence Platform",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern UI
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        border: none;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: 600;
        padding: 0.5rem 1rem;
    }
    .stButton>button:hover {
        background: linear-gradient(90deg, #764ba2 0%, #667eea 100%);
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'projects' not in st.session_state:
    st.session_state.projects = []
if 'papers' not in st.session_state:
    st.session_state.papers = []
if 'search_history' not in st.session_state:
    st.session_state.search_history = []

# Import modules
try:
    from semantic_search import SemanticSearch
    from project_manager import ProjectManager
    from ai_features import AIFeatures
except ImportError:
    st.error("Required modules not found. Please ensure all files are in place.")
    st.stop()

# Initialize components
@st.cache_resource
def init_semantic_search():
    return SemanticSearch()

@st.cache_resource
def init_project_manager():
    return ProjectManager()

@st.cache_resource
def init_ai_features():
    return AIFeatures()

semantic_search = init_semantic_search()
project_manager = init_project_manager()
ai_features = init_ai_features()

# Sidebar navigation
st.sidebar.title("📚 LibraryOcean")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["🏠 Home", "🔍 Semantic Search", "📁 Projects", "🤖 AI Features", "📊 Analytics"]
)

# Home Page
if page == "🏠 Home":
    st.markdown('<h1 class="main-header">LibraryOcean</h1>', unsafe_allow_html=True)
    st.markdown("### A Unified Research Intelligence Platform")
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>🔍 Semantic Search</h3>
            <p>AI-powered discovery using advanced embeddings and FAISS indexing for fast, accurate research paper retrieval.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>📁 Project Management</h3>
            <p>Organize your research projects, track papers, and collaborate with your team seamlessly.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>🤖 AI Features</h3>
            <p>Leverage AI for paper summarization, reproducibility scoring, and intelligent recommendations.</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Quick stats
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Projects", len(st.session_state.projects))
    with col2:
        st.metric("Papers Indexed", len(st.session_state.papers))
    with col3:
        st.metric("Search Queries", len(st.session_state.search_history))
    with col4:
        st.metric("AI Analyses", "0")

# Semantic Search Page
elif page == "🔍 Semantic Search":
    st.title("🔍 Semantic Search")
    st.markdown("Search through research papers using AI-powered semantic understanding")
    
    search_query = st.text_input("Enter your search query", placeholder="e.g., machine learning in healthcare")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        num_results = st.slider("Number of results", 1, 100, 5)
    with col2:
        search_button = st.button("🔍 Search", use_container_width=True)
    
    if search_button and search_query:
        with st.spinner("Searching through research papers..."):
            results = semantic_search.search(search_query, k=num_results)
            
            if results:
                st.session_state.search_history.append({
                    'query': search_query,
                    'timestamp': time.time(),
                    'results_count': len(results)
                })
                
                st.success(f"Found {len(results)} relevant papers")
                
                for i, result in enumerate(results, 1):
                    with st.expander(f"📄 {result.get('title', 'Untitled Paper')} (Score: {result.get('score', 0):.3f})"):
                        st.write(f"**Abstract:** {result.get('abstract', 'No abstract available')}")
                        st.write(f"**Authors:** {result.get('authors', 'Unknown')}")
                        st.write(f"**Year:** {result.get('year', 'Unknown')}")
                        if result.get('url'):
                            st.markdown(f"[🔗 View Paper]({result['url']})")
            else:
                st.warning("No results found. Try a different query.")
    
    # Search History
    if st.session_state.search_history:
        st.markdown("---")
        st.subheader("Recent Searches")
        for search in reversed(st.session_state.search_history[-5:]):
            st.text(f"🔍 {search['query']} - {search['results_count']} results")

# Projects Page
elif page == "📁 Projects":
    st.title("📁 Research Projects")
    
    tab1, tab2, tab3 = st.tabs(["My Projects", "Create Project", "Project Analytics"])
    
    with tab1:
        projects = project_manager.get_projects()
        
        if projects:
            for project in projects:
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    with col1:
                        st.subheader(project['title'])
                        st.write(project['description'])
                    with col2:
                        st.metric("Papers", project.get('papers_count', 0))
                    with col3:
                        if st.button("Delete", key=f"del_{project['id']}"):
                            project_manager.delete_project(project['id'])
                            st.rerun()
                    st.markdown("---")
        else:
            st.info("No projects yet. Create one in the 'Create Project' tab!")
    
    with tab2:
        st.subheader("Create New Project")
        project_title = st.text_input("Project Title")
        project_description = st.text_area("Project Description", height=100)
        
        if st.button("Create Project"):
            if project_title and project_description:
                project_manager.create_project(project_title, project_description)
                st.success(f"Project '{project_title}' created successfully!")
                st.rerun()
            else:
                st.error("Please fill in all fields")
    
    with tab3:
        st.subheader("Project Analytics")
        if projects:
            df = pd.DataFrame(projects)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No projects to analyze")

# AI Features Page
elif page == "🤖 AI Features":
    st.title("🤖 AI-Powered Features")
    
    feature_tab = st.radio(
        "Select Feature",
        ["📝 Paper Summarization", "🔬 Reproducibility Score", "💡 Recommendations"],
        horizontal=True
    )
    
    if feature_tab == "📝 Paper Summarization":
        st.subheader("Paper Summarization")
        paper_text = st.text_area("Enter paper text or abstract", height=200)
        if st.button("Generate Summary"):
            if paper_text:
                with st.spinner("Generating summary..."):
                    summary = ai_features.summarize_paper(paper_text)
                    st.success("Summary Generated!")
                    st.write(summary)
            else:
                st.error("Please enter paper text")
    
    elif feature_tab == "🔬 Reproducibility Score":
        st.subheader("Reproducibility Score Calculator")
        st.info("This feature analyzes research papers for reproducibility indicators")
        
        paper_metadata = {
            'has_code': st.checkbox("Code Available"),
            'has_data': st.checkbox("Data Available"),
            'has_methods': st.checkbox("Methods Described"),
            'has_results': st.checkbox("Results Reproducible")
        }
        
        if st.button("Calculate Score"):
            score = ai_features.calculate_reproducibility_score(paper_metadata)
            st.metric("Reproducibility Score", f"{score:.1f}/100")
            
            # Progress bar
            st.progress(score / 100)
            
            if score >= 80:
                st.success("Excellent reproducibility!")
            elif score >= 60:
                st.warning("Good, but could be improved")
            else:
                st.error("Needs improvement")
    
    elif feature_tab == "💡 Recommendations":
        st.subheader("AI Recommendations")
        st.info("Get personalized paper recommendations based on your interests")
        
        interest_area = st.text_input("Your research interest", placeholder="e.g., deep learning, genomics")
        if st.button("Get Recommendations"):
            if interest_area:
                with st.spinner("Finding recommendations..."):
                    recommendations = ai_features.get_recommendations(interest_area)
                    for rec in recommendations:
                        st.write(f"📄 **{rec['title']}**")
                        st.write(f"   {rec['reason']}")
                        st.markdown("---")

# Analytics Page
elif page == "📊 Analytics":
    st.title("📊 Analytics Dashboard")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Search Activity")
        if st.session_state.search_history:
            search_df = pd.DataFrame(st.session_state.search_history)
            st.bar_chart(search_df['query'].value_counts())
        else:
            st.info("No search history yet")
    
    with col2:
        st.subheader("Project Distribution")
        if st.session_state.projects:
            projects_df = pd.DataFrame(st.session_state.projects)
            if 'title' in projects_df.columns:
                st.bar_chart(projects_df['title'].value_counts())
        else:
            st.info("No projects yet")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**LibraryOcean v1.0**")
st.sidebar.markdown("Research Intelligence Platform")
