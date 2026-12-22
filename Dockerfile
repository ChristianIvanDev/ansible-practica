FROM python:3.13-slim
WORKDIR /app
COPY roles/estado_api/files/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY roles/estado_api/files/main.py .
# Sin root: OpenShift además asigna un usuario arbitrario al contenedor
USER 1001
ENV MENSAJE="Desplegado en un contenedor"
EXPOSE 8080
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
