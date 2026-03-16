# Maxtest Bridge - Pytest Example

This example demonstrates how to use maxtest-bridge with Pytest and Allure reporting.

## Setup

### 1. Install Dependencies

```bash
# Install from requirements.txt (recommended)
pip install -r requirements.txt

# Or install individually
pip install pytest allure-pytest requests Pillow python-dotenv

# Install maxtest-bridge from source
cd ../../python
pip install -e .
cd ../examples/python-pytest
```

### 2. Configure Environment Variables

**Option 1: Using .env file (Recommended)**

```bash
# Copy the example .env file
cp .env.example .env

# Edit .env and fill in your actual values
# MAXTEST_BASE_URL=https://your-maxtest-instance.com
# MAXTEST_API_KEY=your-actual-api-key
```

**Option 2: Using export commands**

```bash
export MAXTEST_BASE_URL=https://maxtest.example.com
export MAXTEST_API_KEY=your-api-key
export MAXTEST_LAUNCH_NAME="Pytest Example"
```

## Running Tests

### Basic test run with Allure reporting

```bash
pytest --alluredir=allure-results -v
```

### View Allure report

```bash
allure serve allure-results
```

### With automatic upload to Maxtest

```bash
pytest --alluredir=allure-results --maxtest-upload
```

### With custom configuration via CLI

```bash
pytest --alluredir=allure-results \
       --maxtest-upload \
       --maxtest-launch-name "Custom Launch" \
       --maxtest-environment "staging"
```

### Manual upload after tests

```bash
# Run tests first
pytest --alluredir=allure-results

# Then upload manually
maxtest-upload --results-dir allure-results --launch-name "Manual Upload"
```

## File Structure

```
python-pytest/
├── .env.example         # Example environment configuration
├── .gitignore          # Git ignore patterns
├── conftest.py         # Pytest configuration
├── requirements.txt    # Python dependencies
├── test_example.py     # Example tests with Allure annotations
└── README.md          # This file
```

## Configuration Options

Configuration priority (highest to lowest):
1. Command-line arguments
2. Environment variables (from .env file or shell)
3. pytest.ini file

### Available Environment Variables

- `MAXTEST_BASE_URL` - (Required) Base URL of Maxtest API
- `MAXTEST_API_KEY` - (Required) API key for authentication
- `MAXTEST_PROJECT_ID` - (Optional) Project identifier
- `MAXTEST_LAUNCH_NAME` - (Optional) Test launch name
- `MAXTEST_LAUNCH_DESCRIPTION` - (Optional) Test launch description
- `MAXTEST_ENVIRONMENT` - (Optional) Test environment (e.g., staging, production)
- `MAXTEST_VERSION` - (Optional) Application version being tested
- `MAXTEST_TEST_PLAN_ID` - (Optional) Test plan ID to associate with
- `MAXTEST_FAIL_ON_ERROR` - (Optional) Fail test run if upload fails (true/false)

### pytest.ini example

```ini
[pytest]
addopts = 
    --alluredir=allure-results
    --maxtest-upload
    --maxtest-launch-name "Automated Tests"
```

## Test Suite Overview

The example includes 8 comprehensive test scenarios:

1. **User Login Flow** - Nested steps with authentication flow
2. **API User Profile** - Real HTTP requests with JSON validation
3. **Data Processing** - Filtering, aggregation, and transformation
4. **Calculator Operations** - Parametrized tests (5 variations)
5. **Image Attachments** - Binary file attachments demo
6. **Intentional Failure** - Error reporting demonstration
7. **Skipped Test** - Skip functionality example
8. **Environment Config** - Environment validation

Each test includes rich Allure metadata:
- Descriptions (HTML and text)
- Severity levels
- Tags for categorization
- Features and stories (BDD-style)
- Links and issue tracking
- Owners
- Step-by-step execution tracking
- Various attachment types (JSON, text, images)

