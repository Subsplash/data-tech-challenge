FROM mcr.microsoft.com/devcontainers/python:3.12

# Install additional system packages if needed
RUN apt-get update && apt-get install -y \
  sqlite3 \
  && rm -rf /var/lib/apt/lists/*

# Set the working directory
WORKDIR /workspace

RUN <<EOF
cat > requirements.txt <<-'EOT'
# Core data analysis packages
pandas>=2.0.0
numpy>=1.24.0

# SQLite utilities
sqlite-utils>=3.35.0

# Testing
pytest>=7.4.0

# Code quality
black>=23.7.0
flake8>=6.1.0
EOT
pip install -r requirements.txt
EOF
