# Databricks Chatbot App

A simple chatbot application that integrates with Databricks serving endpoints. This app is designed to work seamlessly both in local development and when deployed as a Databricks app.

## Features

- 🚀 Works both locally and as a Databricks app without code changes
- 💬 Chat interface powered by Databricks serving endpoints
- 🎨 Modern UI with Databricks design system
- 🔧 Easy setup with `uv` package manager

## Prerequisites

- Python 3.10 to 3.13 (Note: Python 3.14 is not yet supported by Dash)
- [uv](https://docs.astral.sh/uv/) package manager
- Databricks workspace access
- A Databricks serving endpoint (chat-compatible)

## Installation

1. **Clone or navigate to the project directory:**

```bash
cd my-first-databricks-app
```

2. **Install dependencies using uv:**

```bash
uv sync
```

This will create a virtual environment and install all required dependencies from `pyproject.toml`.

## Local Development

### Setup

1. **Configure your serving endpoint:**

   The project includes a `.env` file with your serving endpoint configuration:
   
   ```env
   SERVING_ENDPOINT=mas-d14ecd46-endpoint
   ```

   To use a different endpoint, edit the `.env` file and update the `SERVING_ENDPOINT` value.

2. **Authenticate with Databricks:**

   Ensure you have Databricks CLI configured or set the following environment variables:
   
   ```bash
   export DATABRICKS_HOST="https://your-workspace.cloud.databricks.com"
   export DATABRICKS_TOKEN="your-access-token"
   ```

### Running the App Locally

Start the development server:

```bash
uv run python app.py
```

The app will be available at `http://127.0.0.1:8050` (or the port shown in your terminal).

### Development Commands

```bash
# Run the app
uv run python app.py

# Install a new dependency
uv add package-name

# Remove a dependency
uv remove package-name

# Update dependencies
uv sync

# Show installed packages
uv pip list
```

## Deployment to Databricks

### Configuration

The app is configured in `app.yaml` to automatically work when deployed to Databricks:

```yaml
command: [
  "python", 
  "app.py"
]

resources:
  - name: serving_endpoint
    serving_endpoint:
      name: mas-d14ecd46-endpoint
      permission: CAN_QUERY

env:
  - name: "SERVING_ENDPOINT"
    value: "{{resources.serving_endpoint.name}}"
```

### Deployment Steps

1. **Ensure you have the Databricks CLI installed:**

```bash
databricks --version
```

2. **Deploy the app:**

```bash
databricks apps deploy <app-name>
```

Replace `<app-name>` with your desired app name.

3. **Access your deployed app:**

After deployment, you can access your app through the Databricks workspace UI under "Apps".

## Project Structure

```
my-first-databricks-app/
├── app.py                      # Main application entry point
├── app.yaml                    # Databricks app configuration
├── DatabricksChatbot.py        # Chatbot UI component
├── model_serving_utils.py      # Utilities for serving endpoint interaction
├── pyproject.toml              # Project dependencies (uv format)
├── requirements.txt            # Legacy requirements file
├── .env                        # Local environment variables (gitignored)
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## How It Works

### Environment Configuration

The app uses a dual configuration approach:

- **Local Development**: Loads environment variables from `.env` file using `python-dotenv`
- **Databricks Deployment**: Reads environment variables injected by the Databricks app platform from `app.yaml`

### Code Flow

1. **app.py** loads environment variables and initializes the Dash application
2. **DatabricksChatbot.py** creates the chat interface and handles user interactions
3. **model_serving_utils.py** manages communication with the Databricks serving endpoint

## Supported Endpoint Types

This app supports the following serving endpoint task types:

- `llm/v1/chat` - Chat completion endpoints
- `agent/v1/chat` - Databricks Agent Framework v1 (chat)
- `agent/v2/chat` - Databricks Agent Framework v2 (chat)
- `agent/v1/responses` - Databricks Agent Framework v1 (responses)
- `agent/v2/responses` - Databricks Agent Framework v2 (responses)

If your endpoint uses a different task type, you'll see a friendly error message with guidance.

## Troubleshooting

### "Unable to determine serving endpoint" Error

**Solution**: Ensure your `.env` file exists and contains the `SERVING_ENDPOINT` variable:

```env
SERVING_ENDPOINT=your-endpoint-name
```

### Authentication Errors

**Solution**: Set up Databricks authentication:

```bash
export DATABRICKS_HOST="https://your-workspace.cloud.databricks.com"
export DATABRICKS_TOKEN="your-access-token"
```

Or use Databricks CLI:

```bash
databricks auth login --host https://your-workspace.cloud.databricks.com
```

### Endpoint Type Not Supported

**Solution**: Verify your endpoint is a chat-compatible endpoint. Check the endpoint configuration in your Databricks workspace under "Serving" → "Endpoints".

### Port Already in Use

**Solution**: If port 8050 is already in use, you can modify `app.py` to use a different port:

```python
if __name__ == '__main__':
    app.run(debug=True, port=8051)  # Change to any available port
```

## Customization

### Changing the Serving Endpoint

1. **For local development**: Update `.env` file
2. **For Databricks deployment**: Update `app.yaml` under `resources.serving_endpoint.name`

### Modifying the UI

Edit `DatabricksChatbot.py` to customize:
- Chat interface layout
- Styling and colors
- Message formatting

### Adjusting Response Parameters

In `DatabricksChatbot.py`, modify the `_call_model_endpoint` method to change:
- `max_tokens`: Maximum response length
- Additional parameters passed to the endpoint

## Development with uv

This project uses `uv` for fast, reliable dependency management:

### Why uv?

- ⚡ Fast dependency resolution and installation
- 🔒 Reliable lockfile for reproducible builds
- 🛠️ Modern Python package management
- 🎯 Compatible with pip and standard Python tools

### Common uv Commands

```bash
# Create a new virtual environment and install dependencies
uv sync

# Run Python scripts
uv run python app.py

# Add a dependency
uv add requests

# Add a dev dependency
uv add --dev pytest

# Update all dependencies
uv sync --upgrade

# Show dependency tree
uv pip tree
```

## Contributing

When making changes:

1. Update dependencies in `pyproject.toml`
2. Run `uv sync` to update `uv.lock`
3. Test locally with `uv run python app.py`
4. Ensure `.env` is not committed (it's in `.gitignore`)

## Resources

- [Databricks Apps Documentation](https://docs.databricks.com/aws/en/generative-ai/agent-framework/chat-app)
- [Databricks Serving Endpoints](https://docs.databricks.com/machine-learning/model-serving/index.html)
- [uv Documentation](https://docs.astral.sh/uv/)
- [Dash Documentation](https://dash.plotly.com/)

## License

[Add your license here]

## Support

For issues or questions:
- Check the [Databricks documentation](https://docs.databricks.com/)
- Review the troubleshooting section above
- Contact your Databricks administrator

