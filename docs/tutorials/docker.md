# Docker Setup Tutorial

Learn how to use Docker for development and deployment of your ML projects.

## Why Docker?

Docker provides:

- **Consistency**: Same environment across dev, staging, and production
- **Isolation**: Dependencies don't conflict with system packages
- **Portability**: Run anywhere Docker runs
- **Scalability**: Easy to scale services

## Prerequisites

- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed (included with Docker Desktop)

## Project Docker Setup

The template includes:

- `docker/Dockerfile` - Production image
- `docker/Dockerfile.dev` - Development image
- `docker/docker-compose.yml` - Multi-service orchestration

## Development with Docker

### Build Development Image

```bash
docker build -t ml-template:dev -f docker/Dockerfile.dev .
```

### Run with Docker Compose

```bash
# Start all services
docker-compose -f docker/docker-compose.yml up

# Start in background
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f app

# Stop services
docker-compose -f docker/docker-compose.yml down
```

### Access Services

Once running, access:

- **Application**: http://localhost:8000
- **MLflow UI**: http://localhost:5000
- **Jupyter Lab**: http://localhost:8888

### Development Workflow

#### Hot Reload

The development setup mounts your source code as a volume, enabling hot reload:

```yaml
volumes:
  - ../src:/app/src  # Changes reflect immediately
```

#### Run Commands

Execute commands in running containers:

```bash
# Run tests
docker-compose exec app pytest

# Format code
docker-compose exec app ruff format .

# Access shell
docker-compose exec app /bin/bash
```

## Production Deployment

### Build Production Image

The production Dockerfile uses multi-stage builds for optimization:

```bash
# Build
docker build -t ml-template:latest -f docker/Dockerfile .

# Run
docker run -p 8000:8000 ml-template:latest
```

### Multi-Stage Build Benefits

1. **Smaller image size**: Only runtime dependencies included
2. **Security**: No build tools in final image
3. **Performance**: Optimized layers

### Environment Variables

Pass configuration via environment variables:

```bash
docker run \
  -e APP_ENV=production \
  -e LOG_LEVEL=WARNING \
  -e MLFLOW_TRACKING_URI=https://mlflow.company.com \
  -p 8000:8000 \
  ml-template:latest
```

Or use an env file:

```bash
docker run --env-file .env.production -p 8000:8000 ml-template:latest
```

## Docker Compose Services

### Application Service

Main application container:

```yaml
app:
  build:
    context: ..
    dockerfile: docker/Dockerfile.dev
  volumes:
    - ../src:/app/src
  ports:
    - "8000:8000"
  environment:
    - APP_ENV=development
```

### MLflow Service

Experiment tracking server:

```yaml
mlflow:
  image: ghcr.io/mlflow/mlflow:v2.9.0
  ports:
    - "5000:5000"
  command: >
    mlflow server
    --backend-store-uri sqlite:///mlflow/mlflow.db
    --default-artifact-root /mlflow/artifacts
    --host 0.0.0.0
```

**Why MLflow in Docker Compose?**

- **Centralized tracking**: All experiments in one place
- **Team collaboration**: Shared experiment history
- **Persistence**: Data survives container restarts
- **Easy setup**: No manual MLflow installation

### Jupyter Service

Interactive development:

```yaml
jupyter:
  build:
    context: ..
    dockerfile: docker/Dockerfile.dev
  ports:
    - "8888:8888"
  command: >
    jupyter lab
    --ip=0.0.0.0
    --no-browser
    --allow-root
```

## Advanced Usage

### Custom Docker Compose

Create `docker-compose.override.yml` for local customizations:

```yaml
version: '3.8'

services:
  app:
    environment:
      - DEBUG=true
      - LOG_LEVEL=DEBUG
    volumes:
      - ./local-data:/app/data
```

### Database Integration

Add a database service:

```yaml
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: mltemplate
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - postgres-data:/var/lib/postgresql/data

volumes:
  postgres-data:
```

### GPU Support

For ML workloads requiring GPU:

```yaml
services:
  app:
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=all
```

Requires:
- NVIDIA Docker runtime
- Compatible GPU drivers

## CI/CD with Docker

### GitHub Actions

Build and push images:

```yaml
- name: Build Docker image
  uses: docker/build-push-action@v5
  with:
    context: .
    file: ./docker/Dockerfile
    push: true
    tags: username/ml-template:latest
```

### Registry

Push to Docker Hub or GitHub Container Registry:

```bash
# Tag image
docker tag ml-template:latest username/ml-template:v1.0.0

# Push to registry
docker push username/ml-template:v1.0.0
```

## Troubleshooting

### Issue: Port already in use

**Solution**: Change port mapping:
```yaml
ports:
  - "8001:8000"  # Use 8001 instead of 8000
```

### Issue: Permission denied

**Solution**: Use non-root user (already configured in Dockerfile):
```dockerfile
USER appuser
```

### Issue: Slow builds

**Solutions**:
- Use build cache: `docker-compose build --no-cache` only when needed
- Multi-stage builds (already implemented)
- `.dockerignore` file to exclude unnecessary files

### Issue: Out of disk space

**Solution**: Clean up Docker:
```bash
# Remove unused images
docker image prune -a

# Remove unused volumes
docker volume prune

# Complete cleanup
docker system prune -a --volumes
```

## Best Practices

1. **Use .dockerignore**: Exclude unnecessary files
2. **Layer optimization**: Order Dockerfile commands from least to most changing
3. **Health checks**: Add health checks for production
4. **Resource limits**: Set CPU and memory limits in production
5. **Secrets management**: Never hardcode secrets in images
6. **Image scanning**: Scan images for vulnerabilities

## Example: Complete Development Setup

```bash
# 1. Clone repository
git clone https://github.com/username/ml-template.git
cd ml-template

# 2. Configure environment
cp .env.example .env
# Edit .env as needed

# 3. Start all services
docker-compose up -d

# 4. Check status
docker-compose ps

# 5. View logs
docker-compose logs -f

# 6. Run tests
docker-compose exec app pytest

# 7. Access services
# App: http://localhost:8000
# MLflow: http://localhost:5000
# Jupyter: http://localhost:8888

# 8. Stop when done
docker-compose down
```

## Production Deployment Example

```bash
# Build production image
docker build -t ml-template:prod -f docker/Dockerfile .

# Run with production config
docker run -d \
  --name ml-template-prod \
  -p 80:8000 \
  -e APP_ENV=production \
  -e LOG_LEVEL=WARNING \
  --restart unless-stopped \
  ml-template:prod

# Check logs
docker logs -f ml-template-prod

# Stop
docker stop ml-template-prod
docker rm ml-template-prod
```

## Next Steps

- Deploy to [Kubernetes](https://kubernetes.io/)
- Set up [CI/CD pipeline](https://docs.github.com/en/actions)
- Configure [monitoring and logging](https://www.datadoghq.com/)
- Implement [blue-green deployment](https://martinfowler.com/bliki/BlueGreenDeployment.html)
