# LibraryOcean - Streamlit Deployment

A Unified Research Intelligence Platform built with Streamlit.

## Features

- 🔍 **Semantic Search**: AI-powered paper discovery using FAISS and sentence transformers
- 📁 **Project Management**: Organize and track research projects
- 🤖 **AI Features**: Paper summarization, reproducibility scoring, and recommendations
- 📊 **Analytics**: Dashboard for search activity and project insights

## Quick Start

### Local Development

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the app:**
```bash
streamlit run app.py
```

3. **Access the app:**
Open your browser to `http://localhost:8501`

### Docker Deployment

1. **Build and run with Docker Compose:**
```bash
docker-compose -f docker-compose.streamlit.yml up --build
```

2. **Or build and run with Docker:**
```bash
docker build -t libraryocean-streamlit .
docker run -p 8501:8501 libraryocean-streamlit
```

## Project Structure

```
.
├── app.py                 # Main Streamlit application
├── semantic_search.py     # Semantic search with FAISS
├── project_manager.py     # Project management logic
├── ai_features.py         # AI-powered features
├── requirements.txt       # Python dependencies
├── Dockerfile             # Docker configuration
├── docker-compose.streamlit.yml  # Docker Compose config
└── data/                  # Data storage (papers, projects)
```

## Configuration

The app uses Streamlit's configuration file at `.streamlit/config.toml` for theming and server settings.

## Deployment Options

### Streamlit Cloud
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your repository
4. Deploy!

### AWS/Azure/GCP
Use the provided Dockerfile to deploy to any container platform:
- AWS ECS/Fargate
- Azure Container Instances
- Google Cloud Run
- Kubernetes

### Heroku
```bash
heroku create libraryocean
heroku container:push web
heroku container:release web
```

## Features in Detail

### Semantic Search
- Uses sentence transformers (all-MiniLM-L6-v2) for embeddings
- FAISS for fast similarity search
- Fallback to keyword matching if FAISS unavailable

### Project Management
- Create, view, and delete research projects
- Track papers per project
- JSON-based storage (easily upgradeable to database)

### AI Features
- **Paper Summarization**: Extract key points from research papers
- **Reproducibility Score**: Calculate score based on code/data availability
- **Recommendations**: Get personalized paper suggestions

## Requirements

- Python 3.9+
- 2GB+ RAM (for FAISS and transformers)
- Internet connection (for downloading models on first run)

## Troubleshooting

### Model Download Issues
If models fail to download, they will be downloaded automatically on first use. Ensure you have internet connectivity.

### FAISS Installation
If FAISS installation fails, the app will fall back to cosine similarity using scikit-learn.

### Port Already in Use
Change the port in `docker-compose.streamlit.yml` or use:
```bash
streamlit run app.py --server.port 8502
```

## License

See LICENSE file for details.
