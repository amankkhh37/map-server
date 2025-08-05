# MCP Server GitHub Assistant

This project provides an automated assistant to interact with your GitHub account using natural language queries. It leverages Azure OpenAI and the GitHub MCP server to perform operations such as listing repositories and more.

## Features

- Natural language interface to GitHub via an AI assistant
- Uses Azure OpenAI GPT-4o for language understanding
- Securely interacts with GitHub using your personal access token
- Runs the GitHub MCP server in a Docker container

## Prerequisites

- Python 3.8+
- Docker installed and running (**Docker installation is required**)
- Azure OpenAI access and deployment
- GitHub Personal Access Token with appropriate permissions

## Setup

1. **Clone the repository**  
   ```sh
   git clone <this-repo-url>
   cd map-server
   ```

2. **Install Docker (Required)**  
   Docker is essential for running the GitHub MCP server.  
   - [Get Docker](https://docs.docker.com/get-docker/)  
   - Follow the instructions for your operating system and ensure Docker is running before proceeding.

3. **Create a `.env` file** in the project directory with the following content:
   ```
   OPENAI_API_KEY=your-azure-openai-api-key
   GITHUB_PERSONAL_ACCESS_TOKEN=your-github-token
   ```

4. **Install dependencies**  
   It is recommended to use a virtual environment:
   ```sh
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Ensure Docker is running**  
   The assistant uses Docker to run the GitHub MCP server.

## Running the Assistant

```sh
python mcp-test.py
```

The assistant will prompt for a task (by default, it lists all repositories in your GitHub account).

## Guidelines for Implementation

- **Environment Variables:**  
  Store sensitive keys in the `.env` file. Never hardcode secrets in the codebase.

- **Azure OpenAI Setup:**  
  Make sure your Azure OpenAI deployment name, endpoint, and API version match your Azure portal configuration.

- **GitHub Token:**  
  The GitHub token must have sufficient permissions for the operations you want to perform (e.g., `repo` scope for repository access).

- **Modularity:**  
  The code is modularized for clarity. If you add new features, follow the pattern of separating configuration, client creation, and execution logic.

- **Error Handling:**  
  The script will raise clear errors if required environment variables are missing.

- **Extending Functionality:**  
  To add new tasks, modify the `task` argument in `run_agent()` or extend the agent's capabilities as needed.

## Troubleshooting

- Ensure Docker is installed and running.
- Check that your Azure OpenAI and GitHub credentials are correct.
- Review error messages for missing environment variables or permissions.

## License

This project is for internal or educational use. Please check with your organization for licensing and usage policies.
