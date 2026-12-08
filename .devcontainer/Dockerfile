# 1. Use a stable Python version (3.14 is very experimental/unreleased)
FROM python:3.14-slim

# Prevent Python from writing pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    openssh-client \
    && rm -rf /var/lib/apt/lists/*

# Create a non-root user
ARG USERNAME=vscode
ARG USER_UID=1000
ARG USER_GID=$USER_UID

RUN groupadd --gid $USER_GID $USERNAME \
    && useradd --uid $USER_UID --gid $USER_GID -m $USERNAME

# 2. Pre-create the workspace directory with correct permissions
RUN mkdir -p /workspaces/advent-of-code && chown -R $USERNAME:$USERNAME /workspaces

# Set the working directory early
WORKDIR /workspaces/advent-of-code

# Switch to the non-root user
USER $USERNAME

# 3. Ensure the local bin is in PATH for pip installs
ENV PATH="/home/${USERNAME}/.local/bin:${PATH}"

# Install Python dependencies
RUN pip install --no-cache-dir advent-of-code-data numpy scipy

# Set the default shell to bash for a better terminal experience
ENV SHELL=/bin/bash