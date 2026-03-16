"""
Example: Pytest integration with maxtest-bridge and Allure

This example demonstrates how to use the maxtest-bridge Pytest plugin
with comprehensive Allure reporting features.

References the playwright-typescript example for Allure integration patterns.
"""

import json
import pytest
import allure
import requests
from io import BytesIO
from PIL import Image


@allure.feature("Authentication")
@allure.story("User can login with valid credentials")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("smoke", "ui", "authentication")
@allure.link("https://maxtest.io/docs/auth", name="Auth Documentation")
@allure.issue("JIRA-123", "https://jira.example.com/browse/JIRA-123")
@allure.title("User Login Flow with Multiple Steps")
@allure.description("""
<h1>User Login Test</h1>
<p>This test verifies the complete user login flow including:</p>
<ul>
    <li>Form validation</li>
    <li>Credential verification</li>
    <li>Session creation</li>
</ul>
""")
def test_user_login_flow():
    """Test complete user login flow with nested steps."""
    
    with allure.step("Navigate to login page"):
        login_url = "https://example.com/login"
        allure.attach(login_url, "Login URL", allure.attachment_type.TEXT)
    
    with allure.step("Validate login form"):
        with allure.step("Check username field is present"):
            assert True, "Username field found"
        
        with allure.step("Check password field is present"):
            assert True, "Password field found"
        
        with allure.step("Check submit button is enabled"):
            assert True, "Submit button is enabled"
    
    with allure.step("Submit login credentials"):
        credentials = {
            "username": "testuser@example.com",
            "password": "********"
        }
        allure.attach(
            json.dumps(credentials, indent=2),
            "Login Credentials",
            allure.attachment_type.JSON
        )
        
        # Simulate successful login
        assert True
    
    with allure.step("Verify successful authentication"):
        session_token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
        allure.attach(session_token[:50] + "...", "Session Token", allure.attachment_type.TEXT)
        assert len(session_token) > 0


@allure.feature("API")
@allure.story("GET user profile returns correct data")
@allure.severity(allure.severity_level.BLOCKER)
@allure.tag("api", "integration", "user-profile")
@allure.label("layer", "api")
@allure.label("owner", "api-team@example.com")
@allure.title("API: Fetch User Profile")
@allure.description("Verifies that the user profile API returns valid JSON with expected fields.")
def test_api_get_user_profile():
    """Test API endpoint for fetching user profile."""
    
    with allure.step("GET User Profile from GitHub API"):
        with allure.step("Send GET request to /users/github"):
            response = requests.get("https://api.github.com/users/github")
            
            # Attach request details
            allure.attach(
                f"GET {response.url}",
                "Request URL",
                allure.attachment_type.TEXT
            )
        
        with allure.step("Verify response status code is 200"):
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        
        with allure.step("Verify response contains valid JSON"):
            body = response.json()
            allure.attach(
                json.dumps(body, indent=2),
                "Response Body",
                allure.attachment_type.JSON
            )
        
        with allure.step("Verify required fields are present"):
            assert "login" in body, "Login field missing"
            assert "id" in body, "ID field missing"
            assert body["login"] == "github", f"Expected login 'github', got '{body['login']}'"


@allure.feature("Data Processing")
@allure.story("Data transformation and validation")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("data", "unit")
@allure.label("owner", "data-team@example.com")
@allure.title("Data Processing Pipeline")
@allure.description("Tests data transformation, filtering, and aggregation operations.")
def test_data_processing_pipeline():
    """Test data processing with multiple assertions."""
    
    with allure.step("Initialize test data"):
        data = [
            {"id": 1, "name": "Alice", "age": 30, "active": True},
            {"id": 2, "name": "Bob", "age": 25, "active": True},
            {"id": 3, "name": "Charlie", "age": 35, "active": False},
            {"id": 4, "name": "Diana", "age": 28, "active": True},
            {"id": 5, "name": "Eve", "age": 32, "active": True},
        ]
        allure.attach(
            json.dumps(data, indent=2),
            "Input Data",
            allure.attachment_type.JSON
        )
    
    with allure.step("Filter active users"):
        active_users = [user for user in data if user["active"]]
        assert len(active_users) == 4, f"Expected 4 active users, got {len(active_users)}"
        allure.attach(str(len(active_users)), "Active User Count", allure.attachment_type.TEXT)
    
    with allure.step("Calculate average age"):
        avg_age = sum(user["age"] for user in active_users) / len(active_users)
        assert avg_age == 28.75, f"Expected average age 28.75, got {avg_age}"
        allure.attach(str(avg_age), "Average Age", allure.attachment_type.TEXT)
    
    with allure.step("Find youngest active user"):
        youngest = min(active_users, key=lambda u: u["age"])
        assert youngest["name"] == "Bob", f"Expected Bob, got {youngest['name']}"
        allure.attach(
            json.dumps(youngest, indent=2),
            "Youngest User",
            allure.attachment_type.JSON
        )


@allure.feature("Calculator")
@allure.story("Basic arithmetic operations")
@allure.severity(allure.severity_level.MINOR)
@allure.tag("unit", "parametrized")
@allure.title("Parametrized Calculator Tests")
@pytest.mark.parametrize("operation,a,b,expected", [
    ("add", 1, 2, 3),
    ("add", 5, 7, 12),
    ("subtract", 10, 3, 7),
    ("multiply", 4, 5, 20),
    ("divide", 15, 3, 5),
])
def test_calculator_operations(operation, a, b, expected):
    """Parametrized test for calculator operations with Allure."""
    allure.dynamic.description(f"Test {operation} operation: {a} {operation} {b} = {expected}")
    allure.dynamic.title(f"Calculator: {operation.capitalize()} {a} and {b}")
    
    with allure.step(f"Perform {operation} operation"):
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            result = a / b
        else:
            raise ValueError(f"Unknown operation: {operation}")
        
        allure.attach(str(result), "Calculation Result", allure.attachment_type.TEXT)
    
    with allure.step(f"Verify result equals {expected}"):
        assert result == expected, f"Expected {expected}, got {result}"


@allure.feature("Reporting")
@allure.story("Screenshot attachments")
@allure.severity(allure.severity_level.TRIVIAL)
@allure.tag("ui", "screenshot")
@allure.title("Test with Image Attachment")
@allure.description("Demonstrates how to attach images to test reports.")
def test_with_image_attachment():
    """Test that creates and attaches an image."""
    
    with allure.step("Generate test image"):
        # Create a simple colored image
        img = Image.new('RGB', (400, 300), color=(73, 109, 137))
        img_bytes = BytesIO()
        img.save(img_bytes, format='PNG')
        img_bytes.seek(0)
        
        allure.attach(
            img_bytes.getvalue(),
            "Test Screenshot",
            allure.attachment_type.PNG
        )
    
    with allure.step("Verify image was created"):
        assert img.size == (400, 300), f"Expected size (400, 300), got {img.size}"
        allure.attach(f"{img.size[0]}x{img.size[1]}", "Image Dimensions", allure.attachment_type.TEXT)


@allure.feature("Error Handling")
@allure.story("Failure scenarios")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("negative", "error-handling")
@allure.title("Intentional Failure Example")
@allure.description("This test demonstrates failure reporting with detailed error information and attachments.")
def test_intentional_failure():
    """An intentionally failing test to demonstrate error reporting."""
    
    with allure.step("Setup test data"):
        test_data = {"status": "error", "message": "Something went wrong"}
        allure.attach(
            json.dumps(test_data, indent=2),
            "Error State",
            allure.attachment_type.JSON
        )
    
    with allure.step("Perform operation that will fail"):
        # Attach information before failure
        allure.attach("About to fail intentionally", "Pre-Failure Note", allure.attachment_type.TEXT)
        
        # This assertion will fail
        assert False, "This test is designed to fail for demonstration purposes"


@allure.feature("Test Management")
@allure.story("Skipped tests")
@allure.severity(allure.severity_level.TRIVIAL)
@allure.tag("skipped", "example")
@allure.title("Skipped Test Example")
@allure.description("This test is intentionally skipped to demonstrate skip functionality.")
@pytest.mark.skip(reason="Example of skipped test - not meant to run")
def test_skipped_example():
    """A skipped test example."""
    # This test body won't execute
    pass


@allure.feature("Configuration")
@allure.story("Environment validation")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("smoke", "environment")
@allure.title("Environment Configuration Check")
@allure.description("Validates that the test environment is properly configured.")
def test_environment_configuration():
    """Test environment configuration and dependencies."""
    
    with allure.step("Check Python packages"):
        import sys
        python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
        allure.attach(python_version, "Python Version", allure.attachment_type.TEXT)
        assert sys.version_info >= (3, 8), "Python 3.8+ required"
    
    with allure.step("Verify required modules are available"):
        modules = ["pytest", "allure", "requests", "PIL"]
        for module_name in modules:
            try:
                __import__(module_name)
                status = "✓ Available"
            except ImportError:
                status = "✗ Missing"
            
            allure.attach(status, f"Module: {module_name}", allure.attachment_type.TEXT)
        
        # All imports succeeded if we reach here
        assert True
    
    with allure.step("Log environment summary"):
        env_summary = {
            "python_version": python_version,
            "test_framework": "pytest",
            "reporting": "allure",
            "bridge": "maxtest-bridge"
        }
        allure.attach(
            json.dumps(env_summary, indent=2),
            "Environment Summary",
            allure.attachment_type.JSON
        )
