# Kubernetes Microservices Performance and Fault Tolerance

Two small Python (Flask) services that put controlled CPU and memory load on a cluster. I used them in a project on a 3-node K3s cluster on Azure Ubuntu VMs, monitored with Prometheus and Grafana.

This repository contains the service code, Dockerfiles, Kubernetes manifests (including the load generator and monitoring stack) and screenshots from the cluster.

## Services

| Service | Port | Endpoint | Effect |
|---|---|---|---|
| CPU | 8080 | `/work?ms=500` | Keeps the CPU busy for the given time |
| Memory | 8081 | `/alloc?mb=50&seconds=30` | Allocates memory; expired blocks are freed on the next request |

## Run with Docker

```sh
docker build -f Dockerfile.cpu -t cpu-service .
docker run -p 8080:8080 cpu-service

docker build -f Dockerfile.mem -t mem-service .
docker run -p 8081:8081 mem-service
```

The endpoints have no authentication or input limits. Run them only on a test network.

## Deploy on K3s

The manifests use the images `nbashabo/cpu-service:v1` and `nbashabo/mem-service:v1`; change these to your own if needed. Set a Grafana password in `k8s/prometheus-grafana-stack.yaml` first.

```sh
kubectl create namespace final-project
kubectl apply -f k8s/final-project-workloads.yaml
kubectl apply -f k8s/load-test.yaml
kubectl apply -f k8s/prometheus-grafana-stack.yaml
```

## Screenshots

![Cluster nodes](screenshots/01-cluster-nodes.png)
![Running pods](screenshots/02-pods-running.png)
![Services](screenshots/03-services.png)
![Node resource usage](screenshots/04-top-nodes.png)
![Pod resource usage](screenshots/05-top-pods.png)

Grafana dashboard setup (no metrics displayed in this capture):

![Grafana dashboard](screenshots/06-grafana-dashboard.png)
