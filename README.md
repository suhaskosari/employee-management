# Employee Management CRUD - Microservices + Kubernetes
This project contains a simple Employee Management CRUD application implemented as microservices:
- backend: Flask REST API (CRUD for employees)
- frontend: Flask server rendering a minimal web UI that calls the backend
- database: Postgres (initialized with SQL)

It includes Dockerfiles for backend & frontend, a docker-compose for local testing, and Kubernetes manifests (k8s/) for deployment to a cluster.

## Quick start (docker-compose)
1. Build and run:
   ```bash
   docker-compose up --build
   ```
2. Open http://localhost:8080 to use the frontend. Backend is at http://localhost:5000.

## Kubernetes (example)
1. Replace images in k8s/*.yaml with your Docker Hub images (YOUR_DOCKERHUB_USER/...).
2. Apply manifests:
   ```bash
   kubectl apply -f k8s/namespace.yaml
   kubectl apply -f k8s/postgres-statefulset.yaml
   kubectl apply -f k8s/backend-deployment.yaml
   kubectl apply -f k8s/frontend-deployment.yaml
   kubectl apply -f k8s/ingress.yaml
   kubectl apply -f k8s/hpa.yaml
   ```

## Notes
- Change DB credentials and JWT/Secrets for production.
- This is a demo app for the assignment; expand authentication and validation for production usage.
