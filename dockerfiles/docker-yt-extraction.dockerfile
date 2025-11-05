FROM localhost:5000/my-kestra-python:ffmpeg-kestraMaster

RUN pip install google-api-python-client

CMD ["python"]