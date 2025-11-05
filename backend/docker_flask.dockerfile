FROM localhost:5000/my-kestra-python:ffmpeg-kestraMaster


# Optionally, set a working directory
WORKDIR /app

COPY requirementsFlask.txt .
# Install necessary packages
RUN pip install --no-cache-dir -r requirementsFlask.txt

COPY flaskserver.py .

# Set an entrypoint or keep it open for tasks
CMD ["python","flaskserver.py"]