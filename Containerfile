FROM registry.access.redhat.com/ubi9/python-312:latest
WORKDIR /app
COPY app.py .
USER 1001
CMD ["python", "app.py"]
