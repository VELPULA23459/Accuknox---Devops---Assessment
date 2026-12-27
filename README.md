# AccuKnox DevOps Trainee Assessment

## Candidate
Velpula Himaja

## Problem Statement 1
Containerization and deployment of the Wisecow application using Docker, Kubernetes, GitHub Actions and TLS.

## Problem Statement 2
- Log File Analyzer using Python
- Application Health Checker using Python

## Technologies Used
- Docker
- Kubernetes
- GitHub Actions
- Docker Hub
- Helm
- Traefik Ingress Controller
- OpenSSL
- Python

## Implementation Status

| Task | Status |
|---|---|
| Dockerization | Completed |
| Docker Image Build and Push | Verified |
| Kubernetes Deployment | Verified |
| Kubernetes Service | Verified |
| GitHub Actions CI | Successful |
| Traefik Ingress | Configured |
| HTTPS/TLS Verification | Successful |
| Log File Analyzer | Tested |
| Application Health Checker | Tested |
| Automatic Deployment (Challenge Goal) | Configured, not tested |

## Testing Results
- Two Kubernetes application pods were running successfully.
- Docker images were successfully published to Docker Hub.
- GitHub Actions workflow completed successfully.
- HTTPS communication was verified using a local self-signed TLS certificate.
- The application returned HTTP 200 OK over HTTPS.

## Docker Hub Repository
velpulahimaja234/wisecow

## Original Application
https://github.com/nyrahul/wisecow

## Documentation
Refer to ASSESSMENT.md for detailed implementation steps.
