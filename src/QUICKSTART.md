# Quick Start Guide

Get the Multi-Agent Task System running in 5 minutes!

## Prerequisites

- Python 3.10+ installed
- Azure OpenAI API key and endpoint

## Setup Steps

### 1. Configure Environment

Copy the example environment file:

```bash
copy .env.example .env
```

Edit `.env` and add your Azure OpenAI credentials:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-4
```

### 2. Install Dependencies

**Option A: Using provided scripts (Windows)**

Just double-click `run_console.bat` or `run_api.bat` - they handle everything!

**Option B: Manual installation**

```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt
```

### 3. Run the Application

**Console Application:**

```bash
# Windows
run_console.bat

# Or manually
python -m src.console.main
```

**REST API:**

```bash
# Windows
run_api.bat

# Or manually
python -m src.api.app
```

## Try It Out!

### Console Examples:

```
> give me application virtual machines
> cleanup old virtual images
> show build agent status
> list resource groups
```

### API Examples:

```bash
# Health check
curl http://localhost:5000/api/health

# Process a task
curl -X POST http://localhost:5000/api/task \
  -H "Content-Type: application/json" \
  -d "{\"query\": \"list all virtual machines\"}"
```

## Docker Quick Start

If you have Docker installed:

```bash
# Make sure .env is configured first!

# Start everything
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

## Next Steps

- Review the full [README.md](README.md) for detailed documentation
- Check the architecture plan for system design details
- Extend the system by adding new agents or implementing real tools
- Test with different natural language queries

## Troubleshooting

**"Module not found" errors:**
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

**Azure OpenAI errors:**
- Verify your credentials in `.env`
- Check that AZURE_OPENAI_DEPLOYMENT matches your model name
- Ensure endpoint URL ends with `/`

**Import errors:**
- Run commands from the project root directory
- Use `-m` flag: `python -m src.console.main`

## Need Help?

See the full [README.md](README.md) for comprehensive documentation and troubleshooting.
