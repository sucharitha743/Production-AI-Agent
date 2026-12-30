\# Production AI Incident Analyzer



An AI-powered production incident monitoring and analysis system that detects application errors, identifies possible root causes, recommends corrective actions, and generates intelligent incident reports.



\## Project Overview



The Production AI Incident Analyzer automates production log analysis and incident monitoring using Python, FastAPI, Ollama, Docker, Kubernetes, Prometheus, and Grafana.



It helps production support and DevOps teams understand application failures, prioritize incidents, monitor API health, and receive automated alerts.



\## Key Features



\- \*\*Log Analysis:\*\* Identifies INFO, WARNING, ERROR, and CRITICAL log events.

\- \*\*Root Cause Detection:\*\* Detects possible database, payment, network, and disk-related issues.

\- \*\*Incident Prioritization:\*\* Assigns incident priorities such as P1.

\- \*\*AI-Powered Analysis:\*\* Uses the local Ollama Llama 3.2 model to generate incident analysis.

\- \*\*Incident Correlation:\*\* Identifies recurring and related incidents.

\- \*\*Incident History:\*\* Maintains historical incident records and trends.

\- \*\*Automated Recommendations:\*\* Suggests corrective actions based on detected issues.

\- \*\*REST API:\*\* Exposes incident analysis through FastAPI.

\- \*\*Email Notifications:\*\* Sends automated incident alerts.

\- \*\*Monitoring:\*\* Exposes Prometheus metrics and visualizes API performance in Grafana.

\- \*\*Containerization:\*\* Packages the application using Docker.

\- \*\*Kubernetes Deployment:\*\* Deploys the application with persistent storage, ConfigMaps, and Secrets.

\- \*\*Security Hardening:\*\* Uses non-root execution, read-only root filesystem, dropped Linux capabilities, and seccomp.



\## Technology Stack



| Category | Technologies |

|---|---|

| Programming | Python |

| AI | Ollama, Llama 3.2 |

| API | FastAPI, Uvicorn |

| Containers | Docker |

| Orchestration | Kubernetes, kind |

| Monitoring | Prometheus |

| Visualization | Grafana |

| Notifications | SMTP Email |

| Configuration | YAML, Kubernetes ConfigMaps and Secrets |

| Version Control | Git, GitHub |



\## Architecture



```text

Application Logs

&#x20;      |

&#x20;      v

Python Log Analyzer

&#x20;      |

&#x20;      v

Incident Detection

&#x20;      |

&#x20;      +----> Root Cause Detection

&#x20;      |

&#x20;      +----> Incident Correlation

&#x20;      |

&#x20;      +----> Severity and Priority

&#x20;      |

&#x20;      v

Ollama AI Analysis

&#x20;      |

&#x20;      v

Incident Report (JSON / TXT)

&#x20;      |

&#x20;      +----> Email Alerts

&#x20;      |

&#x20;      v

FastAPI REST API

&#x20;      |

&#x20;      v

Docker Container

&#x20;      |

&#x20;      v

Kubernetes Deployment

&#x20;      |

&#x20;      +----> Persistent Volume

&#x20;      |

&#x20;      +----> ConfigMap and Secret

&#x20;      |

&#x20;      v

Prometheus Metrics

&#x20;      |

&#x20;      v

Grafana Dashboard and Alerts

```



\## API Endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | `/health` | Checks application health |

| POST | `/analyze` | Runs incident analysis |

| GET | `/metrics` | Exposes Prometheus metrics |



Interactive API documentation:



`http://localhost:8000/docs`



\## Running Locally



\### 1. Clone the repository



```bash

git clone https://github.com/sucharitha743/Production-AI-Agent.git

cd Production-AI-Agent

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install -r requirements.txt

```



\### 4. Start Ollama



Ensure Ollama is installed and the Llama 3.2 model is available:



```bash

ollama pull llama3.2:3b

```



Start the Ollama service if it is not already running.



\### 5. Run the incident analyzer



```bash

python src/log\_analyzer.py

```



\### 6. Start the API



```bash

uvicorn src.api:app --host 0.0.0.0 --port 8000

```



Open:



\- Health: `http://localhost:8000/health`

\- API documentation: `http://localhost:8000/docs`

\- Metrics: `http://localhost:8000/metrics`



\## Docker Deployment



Build the Docker image:



```bash

docker build -t production-ai-agent:v4 .

```



Run the container:



```bash

docker run -d --name production-ai-agent -p 8000:8000 production-ai-agent:v4

```



The container runs the application as a non-root user.



\## Kubernetes Deployment



The application is deployed on a local Kubernetes cluster using kind.



Kubernetes resources include:



\- Deployment

\- Service

\- PersistentVolumeClaim

\- ConfigMap

\- Secret



The deployment includes:



\- Liveness and readiness probes

\- CPU and memory requests and limits

\- Non-root container execution

\- Read-only root filesystem

\- Dropped Linux capabilities

\- RuntimeDefault seccomp profile

\- Persistent report storage



The SMTP credentials are supplied through Kubernetes Secrets and are not stored in the source code.



\## Monitoring and Alerting



Prometheus collects application metrics exposed through `/metrics`.



Grafana provides dashboards for:



\- Total API requests

\- API request rate

\- Successful API requests

\- HTTP error requests

\- API error rate

\- Docker and Kubernetes application metrics



Grafana alert rules monitor high API error rates and send email notifications through the configured contact point.



\## Security Implementation



Security controls implemented in this project:



1\. Docker non-root user.

2\. Kubernetes `runAsNonRoot`.

3\. Read-only root filesystem.

4\. Disabled privilege escalation.

5\. Dropped all Linux capabilities.

6\. RuntimeDefault seccomp profile.

7\. Kubernetes Secrets for SMTP credentials.

8\. Writable temporary storage separated from persistent report storage.

9\. `.gitignore` rules to exclude credentials, local environments, logs, and generated reports.



\## Project Structure



```text

Production-AI-Agent/

|

+-- src/

|   +-- api.py

|   +-- email\_alert.py

|   +-- log\_analyzer.py

|

+-- logs/

+-- reports/

|

+-- Dockerfile

+-- .dockerignore

+-- .gitignore

+-- requirements.txt

|

+-- k8s-configmap.yml

+-- k8s-deployment.yaml

+-- k8s-pvc.yml

+-- k8s-service.yml

|

+-- prometheus.yml

+-- README.md

```



\## Learning Outcomes



Through this project, I implemented and practised:



\- Python automation for production log analysis.

\- AI integration using a locally hosted LLM.

\- REST API development using FastAPI.

\- Docker image creation and container security.

\- Kubernetes deployment and persistent storage.

\- Kubernetes ConfigMaps and Secrets.

\- Prometheus metrics collection.

\- Grafana dashboards and alerting.

\- Production incident monitoring and automated email notifications.

\- Git version control and GitHub project management.



\## Author



\*\*Production AI Incident Analyzer\*\*



GitHub: https://github.com/sucharitha743/Production-AI-Agent

