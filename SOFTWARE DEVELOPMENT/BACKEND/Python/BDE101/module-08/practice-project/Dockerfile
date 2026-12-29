FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt \
    && groupadd --gid 10001 app \
    && useradd --uid 10001 --gid 10001 --no-create-home app
COPY --chown=10001:10001 manage.py .
COPY --chown=10001:10001 deploylab ./deploylab
COPY --chown=10001:10001 inventory ./inventory
USER 10001:10001
EXPOSE 8000
CMD ["gunicorn", "deploylab.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "2", "--timeout", "15", "--access-logfile", "-", "--access-logformat", "%(m)s %(U)s %(s)s %(D)s", "--error-logfile", "-"]
