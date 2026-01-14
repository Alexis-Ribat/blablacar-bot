# On utilise Python 3.10 (plus stable que 3.12 pour nos outils)
FROM python:3.10-slim-bullseye

# 1. Installation des outils système (Chrome + Écran virtuel Xvfb)
RUN apt-get update && apt-get install -y \
    wget \
    gnupg \
    unzip \
    xvfb \
    libxi6 \
    libgconf-2-4 \
    libnss3 \
    libappindicator3-1 \
    libasound2 \
    fonts-liberation \
    libgbm1 \
    libvulkan1 \
    xdg-utils \
    && rm -rf /var/lib/apt/lists/*

# 2. Installation de Google Chrome
RUN wget -q -O - https://dl-ssl.google.com/linux/linux_signing_key.pub | apt-key add - \
    && echo "deb [arch=amd64] http://dl.google.com/linux/chrome/deb/ stable main" >> /etc/apt/sources.list.d/google.list \
    && apt-get update \
    && apt-get install -y google-chrome-stable \
    && rm -rf /var/lib/apt/lists/*

# 3. Installation des librairies Python
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copie du script
COPY main.py .

# 5. Commande par défaut
CMD ["python", "main.py"]