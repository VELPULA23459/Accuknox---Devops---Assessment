# AccuKnox DevOps Trainee Assessment

**Candidate:** Velpula Himaja

## Problem Statement 1: Wisecow Application Deployment

### 1. Dockerization

The Wisecow application was containerized using a
Debian-based Docker image with the required dependencies.

The container runs as a non-root user with UID 10001
and serves the application on port 4499.

The original application is available at:
https://github.com/nyrahul/wisecow

### 2. Continuous Integration

GitHub Actions was configured to automatically build
and push Docker images whenever changes are committed.

Repository variable:
- DOCKERHUB_USERNAME

Repository secret:
- DOCKERHUB_TOKEN

Docker Hub repository:
velpulahimaja234/wisecow

The CI workflow successfully built and published images.
Workflow run #6 completed successfully.

### 3. Kubernetes Deployment

Docker Desktop Kubernetes was used for local deployment.

Kubernetes version: v1.36.1

Create the namespace:

```powershell
kubectl create namespace wisecow
```

Deploy the application using the verified Docker image:

```powershell
kubectl set image --local -f k8s/deployment.yaml wisecow=velpulahimaja234/wisecow:7cc5c8a54b37906b4567fe626d0860fea09ea2a1 -o yaml | kubectl apply -n wisecow -f -
kubectl apply -n wisecow -f k8s/service.yaml
kubectl get pods -n wisecow
kubectl get svc -n wisecow
```

Both application pods reached 1/1 Running status.

The non-root container configuration issue was resolved
by explicitly setting runAsUser to 10001.

### 4. Application Testing

```powershell
kubectl port-forward -n wisecow svc/wisecow 8080:80
```

The application was successfully accessed at:

http://localhost:8080

The expected cow figure and random quotation were displayed.

### 5. TLS and HTTPS Configuration

Traefik was installed using Helm.

```powershell
helm repo add traefik https://traefik.github.io/charts
helm repo update
helm upgrade --install traefik traefik/traefik --namespace traefik --create-namespace --set service.spec.type=ClusterIP --wait --timeout 5m
```

The Traefik pod reached Running status.

A self-signed TLS certificate was generated using OpenSSL.

```powershell
$tlsDir = Join-Path $env:TEMP "wisecow-tls"
New-Item -ItemType Directory -Force -Path $tlsDir

& "$env:ProgramFiles\Git\usr\bin\openssl.exe" req -x509 -nodes -newkey rsa:2048 -days 30 -keyout "$tlsDir\wisecow.key" -out "$tlsDir\wisecow.crt" -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"

kubectl create secret tls wisecow-tls -n wisecow --cert="$tlsDir\wisecow.crt" --key="$tlsDir\wisecow.key"

kubectl apply -n wisecow -f k8s/ingress.yaml
kubectl get ingress -n wisecow
```

HTTPS port forwarding:

```powershell
kubectl port-forward -n traefik svc/traefik 8443:443
```

HTTPS verification from another PowerShell window:

```powershell
curl.exe -v --cacert "$env:TEMP\wisecow-tls\wisecow.crt" --resolve "wisecow.local:8443:127.0.0.1" https://wisecow.local:8443/
```

Observed results:
- Successful TLS connection.
- Certificate hostname validation.
- HTTP/1.1 200 OK.
- Expected Wisecow application response.

The self-signed certificate is intended for local testing.
Production deployments should use a trusted CA-issued
certificate.

### 6. Continuous Deployment (Challenge Goal)

An optional deployment job is included in the GitHub
Actions workflow.

It requires:
- Repository variable ENABLE_CD set to true.
- Production environment secret KUBECONFIG_B64.
- A securely accessible Kubernetes cluster.

Automatic deployment was not enabled or live-tested
because the Kubernetes cluster is running locally.

Manual Kubernetes deployment was successfully verified.

## Problem Statement 2: Python Automation Scripts

### 1. Log File Analyzer

```powershell
python scripts/log_analyzer.py scripts/sample_access.log
```

The script analyzes:
- Total requests
- HTTP 404 errors
- Frequently accessed pages
- Frequently occurring IP addresses

### 2. Application Health Checker

```powershell
python scripts/health_checker.py http://localhost:8080/
```

The script monitors application availability and reports
UP or DOWN based on HTTP responses and connection errors.

Both scripts were tested with sample inputs.

## Final Validation Status

| Requirement | Status |
|---|---|
| Dockerization | Completed |
| Docker Image Build and Push | Verified |
| Kubernetes Deployment | Verified |
| Kubernetes Service | Verified |
| Continuous Integration | Successful |
| Traefik Ingress | Configured |
| HTTPS/TLS Communication | Verified |
| Log File Analyzer | Tested |
| Application Health Checker | Tested |
| Automatic Deployment Challenge | Implemented, not live-tested |

## Security Measures

- Non-root container execution.
- Kubernetes resource limits.
- Disabled privilege escalation.
- Docker Hub credentials stored in GitHub Secrets.
- TLS certificate stored in a Kubernetes TLS Secret.
- Private keys, access tokens and kubeconfig must
  never be committed to the repository.

## Conclusion

The Wisecow application was successfully containerized,
published to Docker Hub, deployed on Kubernetes and
verified through HTTPS communication.

Continuous integration and local deployment testing
were completed successfully.
