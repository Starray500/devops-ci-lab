FROM python:3.15-slim
COPY dist/*.whl /tmp/
RUN pip install --no-cache-dir /tmp/*.whl && rm /tmp/*.whl
USER 10001
CMD ["python", "-c", "from notes import Note; print(Note(title='Hello GHCR').slug())"]
