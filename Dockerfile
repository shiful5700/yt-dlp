FROM python:3.11-slim

# প্রয়োজনীয় টুলস এবং Cloudflare GPG key ও রিপোজিটরি যুক্ত করা
RUN apt-get update && \
    apt-get install -y --no-install-recommends curl gnupg lsb-release ffmpeg ca-certificates && \
    curl -fsSL https://pkg.cloudflareclient.com/pubkey.gpg | gpg --yes --dearmor --output /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg && \
    echo "deb [signed-by=/usr/share/keyrings/cloudflare-warp-archive-keyring.gpg] https://pkg.cloudflareclient.com/ $(lsb_release -cs) main" | tee /etc/apt/sources.list.d/cloudflare-client.list && \
    apt-get update && \
    apt-get install -y --no-install-recommends cloudflare-warp && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir fastapi uvicorn yt-dlp

COPY . .
RUN chmod +x start.sh

CMD ["./start.sh"]
