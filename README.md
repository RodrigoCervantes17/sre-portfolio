# sre-portfolio

A small Python (FastAPI) service that I use to practice platform/SRE work:
containers, Kubernetes, CI/CD, Terraform and observability.

## Endpoints

| Path      | What it means                                  |
|-----------|------------------------------------------------|
| `/health` | Liveness: the process is up (k8s livenessProbe) |
| `/ready`  | Readiness: ready for traffic (k8s readinessProbe) |

## Run it locally

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload --port 8080
curl localhost:8080/health   # {"status":"ok"}
```

## Test

```bash
pytest -q
```

## Docker

```bash
docker build -t mi-servicio:dev .
docker run --rm -p 8080:8080 mi-servicio:dev
```

## Kubernetes

```bash
kubectl apply -f deploy/k8s/deployment.yaml
```

## Layout

```
app/main.py               the FastAPI app
tests/test_main.py        pytest tests
requirements.txt          runtime deps
requirements-dev.txt      runtime + test deps
Dockerfile                container image
deploy/k8s/               Kubernetes manifests
```
