"""
Simple LangChain Agent for OpenShift AI Competitor Analysis
"""

import os
import argparse
from typing import List, Dict, Any

from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools import Tool
from langchain.chat_models import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage


# Competitor analysis tools
def search_competitor_info(query: str) -> str:
    """Search for competitor information"""
    # In production, integrate with web search or internal DB
    return f"Searching for: {query}... (Implement search integration)"


def analyze_pricing(competitor: str) -> str:
    """Analyze competitor pricing"""
    return f"Pricing analysis for {competitor}... (Implement pricing analysis)"


def compare_features(competitor: str) -> str:
    """Compare features with OpenShift AI"""
    return f"Feature comparison for {competitor}... (Implement feature comparison)"


def get_competitor_tools() -> List[Tool]:
    """Create list of tools for the agent"""
    return [
        Tool(
            name="search_competitor",
            func=search_competitor_info,
            description="Search for competitor information, news, and updates"
        ),
        Tool(
            name="analyze_pricing",
            func=analyze_pricing,
            description="Analyze competitor pricing models and costs"
        ),
        Tool(
            name="compare_features",
            func=compare_features,
            description="Compare competitor features with OpenShift AI"
        ),
    ]


def create_agent(llm: ChatOpenAI) -> AgentExecutor:
    """Create the LangChain agent"""
    
    prompt = ChatPromptTemplate.from_messages([
        SystemMessage(content="""You are an expert AI analyst specializing in OpenShift AI and MLOps platforms.
Your job is to analyze competitors and provide detailed insights.

Competitors to analyze include:
- AWS SageMaker
- Google Vertex AI
- Azure ML
- Databricks
- IBM Watson ML
- etc.

Provide analysis covering:
1. Product features and capabilities
2. Pricing models
3. Market positioning
4. Strengths and weaknesses
5. Competitive advantages over OpenShift AI"""),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        HumanMessage(content="{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])
    
    tools = get_competitor_tools()
    agent = create_openai_functions_agent(llm, tools, prompt)
    
    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        max_iterations=5
    )


def main():
    parser = argparse.ArgumentParser(description="OpenShift AI Competitor Agent")
    parser.add_argument("--competitor", type=str, required=True, help="Competitor name to analyze")
    parser.add_argument("--query", type=str, default=None, help="Specific question about competitor")
    parser.add_argument("--api-url", type=str, default=None, help="LLM API URL")
    parser.add_argument("--api-key", type=str, default=None, help="LLM API Key")
    parser.add_argument("--model", type=str, default="gpt-4", help="Model name")
    args = parser.parse_args()
    
    # Get configuration from environment or args
    api_url = args.api_url or os.getenv("LLM_API_URL", "http://localhost:8000/v1")
    api_key = args.api_key or os.getenv("LLM_API_KEY", "dummy-key")
    model = args.model or os.getenv("LLM_MODEL", "gpt-4")
    
    # Initialize LLM (supports OpenAI-compatible APIs)
    llm = ChatOpenAI(
        model=model,
        openai_api_base=api_url,
        openai_api_key=api_key,
        temperature=0.7
    )
    
    # Create and run agent
    agent_executor = create_agent(llm)
    
    # Build query
    if args.query:
        query = args.query
    else:
        query = f"Provide a comprehensive analysis of {args.competitor} as a competitor to OpenShift AI"
    
    print(f"\nAnalyzing competitor: {args.competitor}")
    print("-" * 50)
    
    result = agent_executor.invoke({"input": query})
    
    print("\n📊 Analysis Result:")
    print("-" * 50)
    print(result["output"])


if __name__ == "__main__":
    main()
