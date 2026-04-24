FROM python:3.9-slim
RUN pip install psutil
COPY monitor.py .
# Run the script every time the container starts
CMD ["python", "monitor.py"]
