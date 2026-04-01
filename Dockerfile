# Use a lightweight Python base image to stay under the 8GB RAM limit
FROM python:3.11-slim

# Create a non-root user for Hugging Face Spaces security compliance
RUN useradd -m -u 1000 user
USER user
ENV PATH="/home/user/.local/bin:$PATH"

# Set the working directory
WORKDIR /app

# Copy the requirements file and install dependencies
COPY --chown=user requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the environment code
COPY --chown=user . .

# Set default environment variables (These will be overwritten by the hackathon runner)
ENV API_BASE_URL="https://api.openai.com/v1"
ENV MODEL_NAME="gpt-4o-mini"

# Command to run the baseline agent (or whatever the OpenEnv validator triggers)
CMD ["python", "inference.py"]