# Base image ships Python + the exact Playwright browser binaries that
# match playwright==1.60.0 in requirements.txt. The version tag MUST match
# the pinned pip version exactly, or Playwright can't find its browsers at
# runtime — see https://playwright.dev/python/docs/docker.
FROM mcr.microsoft.com/playwright/python:v1.60.0-noble
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
ENV HEADLESS=true
CMD ["pytest", "-v", "--html=report.html", "--self-contained-html"]