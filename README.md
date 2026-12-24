# Kubernetes Microservices Performance and Fault Tolerance

Two small Python (Flask) services that put controlled CPU and memory load on a cluster. I used them in a project on a 3-node K3s cluster on Azure Ubuntu VMs, monitored with Prometheus and Grafana.

This repository contains the service code and Dockerfiles. Kubernetes manifests, monitoring configuration and load-test scripts are not included.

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
