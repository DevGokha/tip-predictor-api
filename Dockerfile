# 1. Start with an official Python "base image"
FROM python:3.10-slim

# 2. Set the "working directory" inside the container
WORKDIR /app

# 3. Copy your requirements list into the container
COPY requirements.txt .

# 4. Install all the libraries from the list
RUN pip install -r requirements.txt

# 5. Copy all your project files (app, model) into the container
COPY . .

# 6. Tell Docker what command to run when the container starts
CMD ["python", "app.py"]