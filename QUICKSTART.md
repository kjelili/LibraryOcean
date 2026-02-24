# LibraryOcean Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Setup (Optional)
```bash
python verify_setup.py
```

### Step 3: Run the App
```bash
streamlit run app.py
```

That's it! The app will open in your browser at `http://localhost:8501`

## 📋 What You Get

### 🔍 Semantic Search
- Search research papers using natural language
- AI-powered similarity matching
- Fast results with FAISS indexing

### 📁 Project Management
- Create and organize research projects
- Track papers per project
- View project analytics

### 🤖 AI Features
- **Summarization**: Get quick summaries of papers
- **Reproducibility Score**: Evaluate research reproducibility
- **Recommendations**: Discover relevant papers

### 📊 Analytics
- Search activity tracking
- Project insights
- Usage statistics

## 🐳 Docker Quick Start

```bash
docker-compose -f docker-compose.streamlit.yml up
```

## 🌐 Deploy to Cloud

### Streamlit Cloud (Free)
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Deploy in 2 clicks!

See `DEPLOYMENT.md` for detailed instructions.

## ❓ Troubleshooting

### Port Already in Use?
```bash
streamlit run app.py --server.port 8502
```

### Missing Dependencies?
```bash
pip install --upgrade -r requirements.txt
```

### Model Download Issues?
The app will download models automatically on first use. Ensure internet connectivity.

## 📚 Next Steps

- Explore the semantic search feature
- Create your first research project
- Try the AI-powered summarization
- Check out the analytics dashboard

For more details, see `README.md` and `DEPLOYMENT.md`.
