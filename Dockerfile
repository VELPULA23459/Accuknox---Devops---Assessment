FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends \
    bash fortune-mod fortunes-min cowsay netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*
ENV PATH="/usr/games:${PATH}" LC_ALL=C
RUN useradd -u 10001 -m appuser \
    && mkdir -p /app && chown appuser:appuser /app
WORKDIR /app
COPY --chown=appuser:appuser wisecow.sh .
USER appuser
EXPOSE 4499
CMD ["bash", "./wisecow.sh"]
