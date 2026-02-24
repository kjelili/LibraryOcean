# LibraryOcean Deployment Guide

## Pre-Deployment Checklist

- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] Data directories created (`data/`, `models/`)
- [ ] Environment variables configured (if needed)
- [ ] Port 8501 available (or configured differently)

## Local Development

### Standard Run
```bash
streamlit run app.py
```

### Custom Port
```bash
streamlit run app.py --server.port 8502
```

### With Launcher Script
```bash
python run.py
```

## Docker Deployment

### Build Image
```bash
docker build -t libraryocean-streamlit .
```

### Run Container
```bash
docker run -p 8501:8501 libraryocean-streamlit
```

### With Docker Compose
```bash
docker-compose -f docker-compose.streamlit.yml up -d
```

### View Logs
```bash
docker-compose -f docker-compose.streamlit.yml logs -f
```

## Cloud Deployment

### Streamlit Cloud (Easiest)

1. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin <your-repo-url>
git push -u origin main
```

2. **Deploy:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with GitHub
   - Click "New app"
   - Select repository and branch
   - Set main file to `app.py`
   - Click "Deploy"

### AWS (ECS/Fargate)

1. **Build and push to ECR:**
```bash
aws ecr create-repository --repository-name libraryocean
docker build -t libraryocean-streamlit .
docker tag libraryocean-streamlit:latest <account-id>.dkr.ecr.<region>.amazonaws.com/libraryocean:latest
docker push <account-id>.dkr.ecr.<region>.amazonaws.com/libraryocean:latest
```

2. **Create ECS task definition** (use provided Dockerfile)
3. **Deploy to Fargate** with port 8501 exposed

### Google Cloud Run

```bash
gcloud builds submit --tag gcr.io/<project-id>/libraryocean
gcloud run deploy libraryocean --image gcr.io/<project-id>/libraryocean --platform managed --port 8501
```

### Azure Container Instances

```bash
az container create \
  --resource-group myResourceGroup \
  --name libraryocean \
  --image libraryocean-streamlit:latest \
  --dns-name-label libraryocean \
  --ports 8501
```

### Heroku

```bash
heroku create libraryocean
heroku container:push web
heroku container:release web
heroku open
```

## Kubernetes Deployment

1. **Build and push image** to container registry
2. **Update** `infrastructure/k8s/deployment.yml` with your image
3. **Apply:**
```bash
kubectl apply -f infrastructure/k8s/deployment.yml
kubectl apply -f infrastructure/k8s/service.yml
```

## Environment Variables

Create `.streamlit/secrets.toml` for sensitive configuration:

```toml
[database]
url = "postgresql://user:pass@host:5432/db"

[api]
openai_key = "your-key-here"
```

## Monitoring

### Health Check
The app includes a health check endpoint at `/_stcore/health`

### Logs
- **Local:** Check terminal output
- **Docker:** `docker logs <container-id>`
- **Streamlit Cloud:** Available in dashboard
- **Cloud platforms:** Use respective logging services

## Troubleshooting

### Port Already in Use
Change port in `.streamlit/config.toml` or use `--server.port` flag

### Model Download Issues
Ensure internet connectivity on first run. Models are cached after download.

### Memory Issues
- Reduce `num_results` in semantic search
- Use `faiss-cpu` instead of `faiss-gpu` if GPU unavailable
- Increase container memory limits

### FAISS Installation
If FAISS fails, the app automatically falls back to scikit-learn cosine similarity.

## Scaling

### Horizontal Scaling
- Use load balancer (nginx, AWS ALB, etc.)
- Deploy multiple instances
- Use shared storage for `data/` directory

### Vertical Scaling
- Increase container memory/CPU
- Use GPU-enabled FAISS for faster search
- Cache embeddings in Redis

## Backup

### Data Backup
```bash
# Backup projects and papers
tar -czf backup-$(date +%Y%m%d).tar.gz data/
```

### Restore
```bash
tar -xzf backup-YYYYMMDD.tar.gz
```

## Security

- Use HTTPS in production
- Set `enableXsrfProtection = true` in config
- Store secrets in `.streamlit/secrets.toml` (not in git)
- Use environment variables for sensitive data
- Enable authentication if needed (Streamlit Cloud provides this)
