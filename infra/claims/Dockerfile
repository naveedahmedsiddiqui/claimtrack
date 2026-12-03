# Private synthetic-data exercise. Replace the demo HTTP server before
# serving customer traffic. Build with the repository root as context.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY packages/ packages/
COPY services/claims_api/src/ services/claims_api/src/
COPY apps/claimtrack-web/src/ apps/claimtrack-web/src/
COPY infra/claims/cloud_entry.py cloud_entry.py
USER 65532:65532
CMD ["python", "cloud_entry.py"]
