# AI Platform Engineering with Kubernetes

A hands-on learning journey focused on building, deploying, scaling, securing and monitoring AI applications on Kubernetes.

The objective is to combine **Kubernetes, AWS, Python, Cloud Engineering, AI Infrastructure and LLMOps** to develop production-ready AI Platform Engineering skills.

## 🎯 Learning Objectives

- Understand Large Language Models (LLMs) and AI inference.
- Deploy and operate AI applications on Kubernetes.
- Integrate Python applications with LLM inference engines.
- Learn AI model serving using Ollama, vLLM and KServe.
- Understand GPU scheduling and resource optimization.
- Implement AI application autoscaling and observability.
- Build secure AI platforms using IAM, OIDC and Kubernetes RBAC.
- Develop enterprise-level MLOps and LLMOps workflows.

## 🏗️ Learning Architecture

```text
                  Users
                    |
                API Layer
                 FastAPI
                    |
              AI Application
                    |
             LLM Inference API
                    |
              Ollama / vLLM
                    |
               AI Models
                    |
              Kubernetes
                    |
          Monitoring & Security
          Prometheus / Grafana
```

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Container Orchestration | Kubernetes, Minikube, AWS EKS |
| Programming | Python |
| API Framework | FastAPI |
| Containerization | Docker |
| LLM Runtime | Ollama, vLLM |
| Model Serving | KServe |
| MLOps | MLflow, Kubeflow |
| Monitoring | Prometheus, Grafana |
| Cloud | AWS |
| Security | IAM, OIDC, RBAC, Secrets |
| Automation | GitHub Actions |

## 📚 Learning Roadmap

### Phase 1: AI and LLM Fundamentals

- Day 01 – Introduction to LLMs and AI inference
- Day 02 – AI application architecture and troubleshooting
- Day 03 – GPU fundamentals and AI resource requirements
- Day 04 – Introduction to model serving
- Day 05 – AI application deployment concepts

### Phase 2: AI Applications with Kubernetes

- Deploy Ollama on Kubernetes
- Build AI applications using Python and FastAPI
- Containerize AI applications
- Deploy LLM-backed APIs
- Configure Kubernetes Services and DNS
- Configure readiness and liveness probes
- Implement resource requests and limits
- Troubleshoot AI workloads

### Phase 3: AI Model Serving

- Introduction to vLLM
- Model deployment and serving
- KServe architecture
- Model version management
- Inference performance optimization
- Request batching and concurrency
- GPU
