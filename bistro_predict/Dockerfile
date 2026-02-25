# 1. Base Image: Start with a lightweight version of Linux with Python installed
FROM python:3.9-slim

# 2. Work Directory: Set the folder inside the container where we will work
WORKDIR /app

# 3. Copy Dependencies: Move requirements file from your computer to the container
COPY requirements.txt .

# 4. Install: Run the pip command inside the container to install libraries
# --no-cache-dir keeps the image small
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy Code: Move all your current code into the container
COPY . .

# 6. Command: The default command to run when the container starts
# We will use this to launch our Streamlit app later
CMD ["streamlit", "run", "run.py", "--server.port=8501", "--server.address=0.0.0.0"]