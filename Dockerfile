# Página estática: un solo index.html (logos, datos y código ya incrustados).
FROM nginx:1.27-alpine
COPY index.html /usr/share/nginx/html/index.html
EXPOSE 80
