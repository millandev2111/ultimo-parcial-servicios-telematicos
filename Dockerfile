# Dockerfile
FROM debian:bookworm

# Apache + mod_wsgi + Python + venv
RUN apt-get update && apt-get install -y --no-install-recommends \
    apache2 libapache2-mod-wsgi-py3 python3 python3-pip python3-venv ca-certificates \
 && rm -rf /var/lib/apt/lists/*

# venv para evitar PEP 668
RUN python3 -m venv /venv
ENV PATH="/venv/bin:$PATH"

WORKDIR /var/www/webapp

# Dependencias Python en el venv
COPY requirements.txt /var/www/webapp/requirements.txt
RUN pip install --no-cache-dir --upgrade pip \
 && pip install --no-cache-dir -r requirements.txt

# Código de la app
COPY . /var/www/webapp

# Usar la config para Docker (no toca tu config.py del host)
RUN cp /var/www/webapp/config.docker.py /var/www/webapp/config.py

# Confs de Apache
COPY docker/apache/webapp.conf /etc/apache2/sites-available/webapp.conf
COPY docker/apache/webapp-ssl.conf /etc/apache2/sites-available/webapp-ssl.conf

# Habilitar módulos y sites
RUN a2enmod ssl rewrite headers wsgi \
 && a2dissite 000-default.conf \
 && a2ensite webapp.conf webapp-ssl.conf

EXPOSE 80 443
CMD ["apachectl", "-D", "FOREGROUND"]

