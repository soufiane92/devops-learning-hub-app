# DevOps Learning Hub

A full-stack cloud-native application demonstrating modern DevOps, containerization, Kubernetes, AWS, and Infrastructure as Code practices.

## Overview

DevOps Learning Hub is a web application that allows users to manage and organize technical learning resources such as:

- Articles
- Tutorials
- Videos
- GitHub repositories
- Documentation links

The project is intentionally designed to showcase a complete software delivery lifecycle:

- Frontend development with React
- Backend API development with FastAPI
- PostgreSQL database integration
- Containerization with Docker
- Multi-container orchestration with Docker Compose
- Local Kubernetes deployment with Minikube
- Infrastructure provisioning using Terraform
- Image management with AWS ECR
- Kubernetes deployment on AWS EKS

---

# Architecture

## Application Components

```text
┌─────────────┐
│  Frontend   │
│   React     │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Backend    │
│  FastAPI    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ PostgreSQL  │
└─────────────┘
```

---

## Local Docker Architecture

```text
Browser
   │
   ▼
Nginx Reverse Proxy
   │
   ├──────────────► React Frontend
   │
   └──────────────► FastAPI Backend (/api)
                              │
                              ▼
                         PostgreSQL
```

---

## Kubernetes Architecture

```text
                  Ingress
                      │
            ┌─────────┴─────────┐
            │                   │
            ▼                   ▼

      Frontend Pod        Backend Pod
                                 │
                                 ▼

                           PostgreSQL
```

---

## AWS Architecture

```text
Internet
    │
    ▼
AWS Load Balancer
    │
    ▼
Ingress Controller
    │
 ┌──┴────────┐
 ▼           ▼

Frontend   Backend
               │
               ▼

          PostgreSQL
```

---

# Technology Stack

## Frontend

- React
- Vite
- Axios
- Nginx

## Backend

- FastAPI
- SQLAlchemy
- Alembic
- Uvicorn

## Database

- PostgreSQL 16

## Containerization

- Docker
- Docker Compose

## Kubernetes

- Minikube
- kubectl
- Ingress NGINX Controller

## AWS

- Amazon ECR
- Amazon EKS
- VPC
- Load Balancer
- IAM

## Infrastructure as Code

- Terraform

---

# Project Structure

```text
devops-learning-hub/

├── frontend/
│   ├── src/
│   ├── public/
│   ├── Dockerfile
│   └── nginx.conf
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── database.py
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── docker/
│
├── k8s/
│   ├── namespace.yaml
│   │
│   ├── postgres/
│   ├── backend/
│   ├── frontend/
│   └── ingress/
│
├── terraform/
│   ├── modules/
│   │
│   ├── vpc/
│   ├── eks/
│   ├── ecr/
│   │
│   └── environments/
│       └── dev/
│
├── docs/
│
├── .gitignore
├── docker-compose.yml
└── README.md
```

---

# Features

## Learning Resource Management

Users can:

- Create resources

```
POST     /api/resources
```

- Update resources

```
PUT     /api/resources/{id}
```

- Delete resources

```
DELETE     /api/resources/{id}
```

- Search resources

```
GET     /api/resources
```

- Filter resources by category

```
GET     /api/resources/{id}
```

Example categories:

- DevOps
- Kubernetes
- Terraform
- AWS
- Docker
- Python
- Backend
- Frontend

---

# Configuration Management

## Principles

No hardcoded values are stored in source code.

All configuration is externalized through:

- Environment variables
- Docker Compose
- Kubernetes ConfigMaps
- Kubernetes Secrets
- Terraform variables

---

## Environment Variables

### Backend

```env
DATABASE_URL=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_DB=
```

### Frontend

Frontend uses a relative API path:

```javascript
const API_URL = "/api";
```

This ensures the same build works:

- locally
- with Docker Compose
- on Minikube
- on EKS

without code changes.

---

# Local Development

## Start PostgreSQL

```bash
docker run \
  --name postgres \
  -e POSTGRES_USER=appuser \
  -e POSTGRES_PASSWORD=password \
  -e POSTGRES_DB=learninghub \
  -p 5432:5432 \
  postgres:16
```

---

## Start Backend

```bash
uvicorn app.main:app \
  --host 0.0.0.0 \
  --port 8000
```

---

## Start Frontend

```bash
npm install
npm run dev
```

---

# Docker

## Build Frontend

```bash
docker build -t learninghub-frontend .
```

## Build Backend

```bash
docker build -t learninghub-backend .
```

---

# Docker Compose

## Start Application

```bash
docker compose up -d
```

Verify:

```bash
docker compose ps
```

Access:

```text
http://<EC2_PUBLIC_IP>
```

---

## Stop Application

```bash
docker compose down
```

---

# AWS Elastic Container Registry (ECR)

## Create Repository

```bash
aws ecr create-repository \
 --repository-name learninghub-frontend
```

```bash
aws ecr create-repository \
 --repository-name learninghub-backend
```

---

## Push Images

```bash
docker push <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/learninghub-frontend
```

```bash
docker push <ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/learninghub-backend
```

---

# Kubernetes Local Deployment

## Start Minikube

```bash
minikube start
```

## Enable Ingress Controller

```bash
minikube addons enable ingress
```

## Deploy Application

```bash
kubectl apply -f k8s/
```

## Verify Deployment

```bash
kubectl get pods
```

```bash
kubectl get services
```

```bash
kubectl get ingress
```

---

# Terraform Infrastructure

Terraform provisions:

## Networking

- VPC
- Internet Gateway
- NAT Gateway
- Public Subnets
- Private Subnets
- Route Tables

## Container Registry

- Frontend ECR Repository
- Backend ECR Repository

## Kubernetes

- EKS Cluster
- EKS Managed Node Group

---

# AWS Infrastructure Layout

```text
VPC

├── Public Subnet A
├── Public Subnet B
│
├── Private Subnet A
├── Private Subnet B
│
├── Internet Gateway
├── NAT Gateway
│
└── EKS Cluster
      │
      └── Managed Node Group
            ├── m7i-flex.large
            └── m7i-flex.large
```

---

# Provision Infrastructure

## Initialize Terraform

```bash
terraform init
```

## Review Changes

```bash
terraform plan
```

## Deploy

```bash
terraform apply
```

---

# Configure kubectl

```bash
aws eks update-kubeconfig \
 --region eu-west-3 \
 --name learninghub-eks
```

Verify:

```bash
kubectl get nodes
```

---

# Deploy to Amazon EKS

Deploy all resources:

```bash
kubectl apply -f k8s/
```

Verify:

```bash
kubectl get pods -A
```

```bash
kubectl get ingress
```

---

# Security

The project follows several security best practices.

## No Hardcoded Credentials

- No passwords in source code
- No AWS keys in source code
- No database connection strings in source code

## Secret Management

Sensitive values are stored using:

- Kubernetes Secrets
- Environment Variables
- Terraform Variables
- AWS IAM Roles

## Network Segmentation

Application workloads run inside private subnets.

## Least Privilege Principle

Dedicated IAM roles are used for:

- Terraform deployment
- EKS control plane
- EKS node groups
- ECR image access

---

# Learning Objectives

This project demonstrates hands-on experience with:

- React
- FastAPI
- PostgreSQL
- Docker
- Docker Compose
- Nginx Reverse Proxy
- Kubernetes
- Minikube
- AWS ECR
- AWS EKS
- Terraform
- Infrastructure as Code
- Container Networking
- Kubernetes Ingress
- Secrets Management
- Cloud-Native Deployments

---

# Future Improvements

Potential enhancements:

- GitHub Actions CI/CD
- ArgoCD GitOps deployment
- Amazon RDS PostgreSQL
- Amazon Route53
- AWS Certificate Manager (ACM)
- HTTPS/TLS
- Horizontal Pod Autoscaler (HPA)
- Cluster Autoscaler
- Prometheus Monitoring
- Grafana Dashboards
- Loki Log Aggregation
- AWS CloudWatch Integration

---

# Author

**Soufiane Cherkaoui**

DevOps & Cloud Learning Project

Built to practice and demonstrate modern cloud-native application deployment on AWS using Docker, Kubernetes, Terraform, and EKS.
