# LibraryOcean

A Unified Research Intelligence Platform.

## Features
- 🔍 **AI-powered Semantic Search**: Fast paper discovery using FAISS and sentence transformers
- 📁 **Project Management**: Organize and track research projects
- 🤖 **AI Features**: Paper summarization, reproducibility scoring, and recommendations
- 📊 **Analytics Dashboard**: Track search activity and project insights

## Quick Start

### Option 1: Streamlit (Recommended)

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the app:**
```bash
streamlit run app.py
```

Or use the launcher:
```bash
python run.py
```

3. **Access at:** `http://localhost:8501`

### Option 2: Docker

```bash
docker-compose -f docker-compose.streamlit.yml up --build
```

## Deployment

### Streamlit Cloud
1. Push to GitHub
2. Deploy at [share.streamlit.io](https://share.streamlit.io)

### Docker
Use the provided `Dockerfile` for containerized deployment on any platform:
- AWS ECS/Fargate
- Azure Container Instances  
- Google Cloud Run
- Kubernetes

See `README_STREAMLIT.md` for detailed deployment instructions.

## Project Structure

```
├── app.py                    # Main Streamlit application
├── semantic_search.py        # FAISS-based semantic search
├── project_manager.py        # Project management
├── ai_features.py            # AI-powered features
├── requirements.txt          # Dependencies
├── Dockerfile                # Container configuration
└── data/                     # Data storage
```

## Requirements

- Python 3.9+
- 2GB+ RAM (for FAISS and transformers)
- Internet connection (for model downloads)

## License

See LICENSE file for details.