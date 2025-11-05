FROM pytorch/pytorch



RUN python -m pip install --upgrade pip
# Install your Python dependencies
RUN pip install --no-cache-dir --timeout=1000 \
    sentence-transformers \
    pytube yt-dlp nltk openai \
    openai-whisper

#RUN pip install --no-cache-dir --timeout=1000 torch torchvision torchaudio
#RUN pip install --no-cache-dir --timeout=1000 sentence-transformers
#RUN pip install --no-cache-dir --timeout=1000 pytube yt-dlp nltk openai
#RUN pip install --no-cache-dir --timeout=1000 openai-whisper

# Optional: set a working directory
WORKDIR /app

# Copy your script into the container if you want (optional)
# COPY your_script.py /app/

# Default command can be overridden by Kestra task
CMD ["python"]
