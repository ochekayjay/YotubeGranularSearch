# Use your currently working image as the base
FROM localhost:5000/my-kestra-python:latest

# System dependencies
RUN apt-get update && apt-get install -y ffmpeg && apt-get clean

# Python dependencies
RUN pip install --no-cache-dir kestra nltk==3.8.1
COPY ./nltk_data /usr/local/nltk_data
ENV NLTK_DATA=/usr/local/nltk_data

# Set an explicit NLTK data directory


# Create the directory and preload models
RUN mkdir -p $NLTK_DATA && \
    python3 -c "\
import whisper, sentence_transformers; \
print('Loading Whisper...'); \
whisper.load_model('base'); \
print('Loading Transformers...'); \
sentence_transformers.SentenceTransformer('all-MiniLM-L6-v2'); \
print('Preloading done.')"

# Optional: default command
CMD [ "bash" ]

