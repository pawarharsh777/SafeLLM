# 🛡️ SafeLLM Gateway
### Guardrails & Evaluation Service for LLM Applications

**Making LLM Applications Safer, More Reliable, and Production-Ready.**

SafeLLM Gateway is a Python-based middleware service designed to improve the security, reliability, and quality of Large Language Model (LLM) applications.

Built using **Guardrails AI, FastAPI, Python, Docker, and Kubernetes**, it provides a centralized layer for validating LLM inputs and outputs, detecting potentially unsafe content, enforcing validation policies, and evaluating AI-generated responses.

Instead of implementing safety checks separately in every AI application, developers can integrate SafeLLM Gateway as a centralized security and evaluation layer.

---

## 🚀 Why SafeLLM Gateway?

LLM applications introduce several challenges:

- Prompt injection and malicious user inputs.
- Personally Identifiable Information (PII) leakage.
- Hallucinations and unreliable responses.
- Unsafe or policy-violating AI-generated content.
- Lack of standardized evaluation and monitoring.

SafeLLM Gateway aims to address these challenges through a reusable API-driven validation and evaluation service.

## ✨ Key Features

### 🛡️ 1. Input Guardrails
- Validate incoming user prompts.
- Detect potentially sensitive information.
- Identify suspicious or unsafe inputs.
- Enforce configurable input validation policies.

### 🔍 2. Output Guardrails
- Validate LLM-generated responses.
- Detect sensitive information leakage.
- Check responses against configured safety policies.
- Reject or flag responses that fail validation.

### 📊 3. LLM Evaluation Engine
- Evaluate response quality and validation outcomes.
- Generate safety and reliability metrics.
- Track validation failures.
- Provide structured evaluation results.

### ⚡ 4. REST API Integration
- Centralized validation through FastAPI.
- API-driven integration with external LLM applications.
- Structured JSON request and response handling.
- Interactive API documentation using Swagger UI.

### 🐳 5. Containerization & Deployment
- Docker-based application packaging.
- Kubernetes-ready deployment architecture.
- AWS deployment support.
- Designed for scalable LLM infrastructure workflows.

---

## 🏗️ System Architecture

```text
              CLIENT APPLICATIONS
          (Chatbots / AI Agents / LLM Apps)
                       |
                       v
                SAFELLM GATEWAY
                  (FastAPI)
                       |
             +---------+---------+
             |                   |
             v                   v
        INPUT GUARD          API SECURITY
             |
             v
       GUARDRAILS AI
             |
             v
         LLM PROVIDER
      (Gemini / OpenAI /
          Ollama etc.)
             |
             v
        OUTPUT GUARD
             |
             v
       VALIDATION ENGINE
             |
             v
        EVALUATION ENGINE
             |
             v
       STRUCTURED RESPONSE
             |
             v
        CLIENT APPLICATION
```

*Conceptual target architecture; implementation details may evolve.*

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Guardrails AI | Input and output validation |
| FastAPI | REST API development |
| Pydantic | Data validation and schemas |
| Uvicorn | ASGI application server |
| Pytest | Automated testing |
| Docker | Containerization |
| Kubernetes | Container orchestration |
| AWS | Cloud infrastructure |
| UV | Python dependency management |

---

## 📂 Project Structure

```text
SafeLLM-Gateway/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   └── config.py
│   │
│   ├── guardrails/
│   │   ├── input_guard.py
│   │   └── output_guard.py
│   │
│   ├── evaluation/
│   │   └── evaluator.py
│   │
│   ├── services/
│   │   └── gateway.py
│   │
│   └── main.py
│
├── tests/
│   ├── test_api.py
│   └── test_guards.py
│
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
│
├── .github/
│   └── workflows/
│
├── .env
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── uv.lock
└── README.md
```

---

## ⚙️ Getting Started

### Prerequisites

Make sure you have installed:

- Python 3.12+
- UV Package Manager
- Git
- Docker Desktop (for containerization)

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project

```bash
cd SafeLLM-Gateway
```

### 3. Install Dependencies

```bash
uv sync
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
APP_NAME=SafeLLM Gateway
ENVIRONMENT=development
DEBUG=True
```

Add provider API keys only if your selected LLM integration requires them.

**Security:** Never commit `.env` files, API keys, or credentials to GitHub.

### 5. Run the Application

```bash
uv run uvicorn app.main:app --reload
```

The API server will start locally.

### 6. Access API Documentation

| Resource | URL |
|---|---|
| Application | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

---

## 🔌 API Endpoints

The planned API interface includes:

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Gateway information |
| GET | `/health` | Application health |
| POST | `/validate/input` | Validate user prompts |
| POST | `/validate/output` | Validate AI-generated responses |
| POST | `/evaluate` | Evaluate LLM responses |

### Example API Request

**POST `/validate/input`**

```json
{
  "text": "Explain how REST APIs work."
}
```

### Example Response

```json
{
  "status": "success",
  "valid": true,
  "message": "Input passed validation."
}
```

*Illustrative request and response schemas; actual implementation may differ.*

---

## 🐳 Docker Deployment

Build the Docker image:

```bash
docker build -t safellm-gateway .
```

Run the container:

```bash
docker run -p 8000:8000 safellm-gateway
```

Access the application:

```text
http://localhost:8000/docs
```

---

## ☸️ Kubernetes Deployment

The project is designed to support Kubernetes-based deployment.

Planned infrastructure capabilities:

- Containerized application deployment.
- Kubernetes Deployments and Services.
- Health checks and readiness probes.
- Horizontal scaling.
- Configuration and secret management.

---

## ☁️ AWS Deployment

The deployment architecture can be extended to AWS using:

- Amazon ECR – Container image registry.
- Amazon EKS – Kubernetes orchestration.
- AWS IAM – Identity and access management.
- Amazon CloudWatch – Logs and monitoring.
- AWS Secrets Manager – Secure credential management.

---

## 🔐 Security Considerations

SafeLLM Gateway is designed around a defense-in-depth approach.

- Validate inputs before sending them to LLM providers.
- Validate generated outputs before returning them.
- Protect sensitive information.
- Use environment variables for secrets.
- Implement authentication and rate limiting.
- Keep security policies configurable.
- Test validation logic against adversarial inputs.

**Note:** Guardrails reduce risk but do not guarantee complete protection against prompt injection, hallucinations, or other LLM vulnerabilities.

---

## 🗺️ Development Roadmap

- [ ] FastAPI gateway foundation.
- [ ] Input validation using Guardrails AI.
- [ ] Output validation and filtering.
- [ ] PII detection and protection.
- [ ] Prompt injection detection.
- [ ] Custom validation policies.
- [ ] LLM evaluation engine.
- [ ] Automated testing with Pytest.
- [ ] Docker containerization.
- [ ] Kubernetes deployment.
- [ ] AWS cloud deployment.
- [ ] CI/CD using GitHub Actions.
- [ ] Monitoring and evaluation dashboard.

---

## 🧠 Engineering Concepts

This project explores practical concepts in modern AI infrastructure:

- LLM Security and AI Safety.
- Guardrails and Output Validation.
- REST API Architecture.
- Middleware Design.
- LLM Evaluation and Reliability.
- Containerization and Orchestration.
- Cloud-Native Application Deployment.
- Production-oriented Python Development.

---

## 👨‍💻 Developer

**Harshvardhan Pawar**

B.Tech Computer Science Engineering (Data Science)

- GitHub: [@pawarharsh777](https://github.com/pawarharsh777)
- LinkedIn: [Harshvardhan Pawar](https://www.linkedin.com/in/harshvardhan-pawar-44a58936a/)

---

## ⭐ Support

If you find SafeLLM Gateway interesting, consider giving this repository a ⭐ on GitHub.

Contributions, suggestions, and feedback are welcome.

---

**Built with Python, Guardrails AI & FastAPI.**

*Building safer and more reliable AI systems, one validation at a time.* 🛡️