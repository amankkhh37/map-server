import asyncio
import os
from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import AzureOpenAIChatCompletionClient
from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams


def load_config():
    load_dotenv()
    github_token = os.getenv("GITHUB_PERSONAL_ACCESS_TOKEN")
    if not github_token:
        raise ValueError("GITHUB_PERSONAL_ACCESS_TOKEN not set in environment or .env file")
    openai_api_key = os.getenv("OPENAI_API_KEY")
    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY not set in environment or .env file")
    return github_token, openai_api_key


def create_azure_model_client(api_key):
    return AzureOpenAIChatCompletionClient(
        azure_deployment="gpt-4o",
        model="gpt-4o",
        api_version="2025-01-01-preview",
        azure_endpoint="https://amanbtguptaaccenture-resource.cognitiveservices.azure.com/",
        api_key=api_key,
    )


def create_server_params(github_token):
    return StdioServerParams(
        command="docker",
        args=[
            "run",
            "-i",
            "--rm",
            "-e",
            "GITHUB_PERSONAL_ACCESS_TOKEN",
            "ghcr.io/github/github-mcp-server",
        ],
        env={
            "GITHUB_PERSONAL_ACCESS_TOKEN": github_token,
        },
    )


async def run_agent(model_client, server_params, task):
    async with McpWorkbench(server_params) as mcp:
        agent = AssistantAgent(
            "github_assistant",
            model_client=model_client,
            workbench=mcp,
            reflect_on_tool_use=True,
            model_client_stream=True,
        )
        await Console(agent.run_stream(task=task))


async def main():
    github_token, openai_api_key = load_config()
    model_client = create_azure_model_client(openai_api_key)
    server_params = create_server_params(github_token)
    await run_agent(
        model_client,
        server_params,
        task="give me the list of all repositories in my github account"
    )


if __name__ == "__main__":
    asyncio.run(main())