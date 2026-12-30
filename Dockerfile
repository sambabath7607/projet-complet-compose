# Étape 1 : construire
FROM python:3.14.3 AS construction
RUN python -m venv /venv
COPY requirements.txt .
RUN /venv/bin/pip install --no-cache-dir -r requirements.txt

# Étape 2 : l'image finale
FROM python:3.14.3-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
ENV PATH="/venv/bin:$PATH"
RUN useradd --create-home userapp \
    && mkdir -p staticfiles media \
    && chown userapp:userapp staticfiles media
COPY --from=construction /venv /venv
COPY . .
USER userapp
CMD ["sh", "demarrer.sh"]