cat > app.py << 'EOF'
from flask import Flask, jsonify

app = Flask(_name_)


def calculate_total(prices):
    return sum(prices)


@app.route("/")
def home():
    return jsonify(message="Welcome to ShopKart")


if _name_ == "_main_":
    app.run(host="0.0.0.0", port=5000)
EOF

cat > test_app.py << 'EOF'
from app import app, calculate_total


def test_home_page():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_total():
    assert calculate_total([100, 200, 50]) == 350
EOF

cat > requirements.txt << 'EOF'
flask
pytest
flake8
EOF

cat > Dockerfile << 'EOF'
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "app.py"]
EOF

mkdir -p .github/workflows
cat > .github/workflows/ci.yml << 'EOF'
name: ShopKart CI Pipeline

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  build-and-test:
    runs-on: ubuntu-latest
    steps:
      - name: Get the code
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: pip install -r requirements.txt

      - name: Check code style
        run: flake8 app.py test_app.py

      - name: Run tests
        run: pytest

  docker-build:
    needs: build-and-test
    runs-on: ubuntu-latest
    steps:
      - name: Get the code
        uses: actions/checkout@v4

      - name: Build Docker image
        run: docker build -t shopkart:${{ github.sha }} .
        