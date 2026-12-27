# AccuKnox DevOps Trainee Assessment

The Wisecow application is based on [the supplied upstream repository](https://github.com/nyrahul/wisecow) (Apache-2.0). Clone the upstream project first and retain its original LICENSE and README before copying these solution files into it. The main change in wisecow.sh is the HTTP response handler.

## Problem Statement 1

### Docker smoke test
```bash
docker build -t wisecow:local .
docker run --rm -d --name wisecow -p 4499:4499 wisecow:local
curl -f http://localhost:4499/
docker stop wisecow
```

### GitHub Actions
Create a Docker Hub repository called `wisecow` (publicly pullable), then configure the following repository variable and secret under GitHub Settings > Secrets and variables > Actions:
- Variable: DOCKERHUB_USERNAME
- Secret: DOCKERHUB_TOKEN (Docker Hub write access token)
- Optional variable ENABLE_CD: true only after the deployment setup below is ready.
- Optional production environment secret KUBECONFIG_B64: base64-encoded kubeconfig with limited deployment permissions, connecting to a Kubernetes API reachable by hosted runners.

The workflow builds and pushes a commit-tagged image. The optional deployment job runs only on main when ENABLE_CD is true.

### Kubernetes and TLS
Install Traefik with the traefik IngressClass and websecure entry point (443). Configure certificate and namespace from Bash/WSL:
```bash
kubectl create namespace wisecow
openssl req -x509 -newkey rsa:2048 -sha256 -nodes -days 30 \
  -keyout /tmp/wisecow.key -out /tmp/wisecow.crt \
  -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"
kubectl create secret tls wisecow-tls -n wisecow \
  --cert=/tmp/wisecow.crt --key=/tmp/wisecow.key
```
Use the actual Docker Hub image and commit SHA to deploy manually if automatic deployment is off:
```bash
kubectl set image --local -f k8s/deployment.yaml \
  wisecow=DOCKER_USER/wisecow:COMMIT_SHA -o yaml | kubectl apply -n wisecow -f -
kubectl apply -n wisecow -f k8s/service.yaml -f k8s/ingress.yaml
kubectl rollout status deployment/wisecow -n wisecow
kubectl get pods,svc,ingress -n wisecow
kubectl port-forward -n wisecow svc/wisecow 8080:80
```
From another terminal:
```bash
curl -f http://localhost:8080/
curl --fail --cacert /tmp/wisecow.crt \
  --resolve wisecow.local:443:INGRESS_IP https://wisecow.local/
```
Replace INGRESS_IP with the ingress address. The self-signed certificate is only a local demonstration; use a trusted CA-issued certificate for production. Never commit private keys, tokens or kubeconfig.

## Problem Statement 2
```bash
python scripts/log_analyzer.py scripts/sample_access.log
python scripts/health_checker.py http://localhost:8080/
```
The analyzer summarizes requests, 404 errors, popular pages and IP addresses. The checker returns UP for a final 2xx response, otherwise DOWN, and reports availability across samples.

## Validation status
The Python scripts have been tested locally with sample records, HTTP 200, HTTP 404, and a failed connection. The Docker build, container registry push, Kubernetes deployment, and HTTPS/CD tests still need to run in the candidate's environment.
