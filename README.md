# OpenShift AI Competitor Agent

AI Agent for analyzing OpenShift AI competitors using LangChain and external LLM.

## Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env
# Edit .env with your LLM API settings

# 3. Run the agent
python src/agent.py --competitor "AWS SageMaker"
```

## Architecture

- **LangChain**: LLM framework
- **External LLM**: Connect to your private LLM inference service
- **K8s Deployment**: Ready for private cluster deployment

## Environment Variables

| Variable | Description |
|----------|-------------|
| `LLM_API_URL` | Your LLM API endpoint |
| `LLM_API_KEY` | API key for authentication |
| `LLM_MODEL` | Model name to use |

## Kubernetes Deployment

```bash
kubectl apply -f k8s/
```
