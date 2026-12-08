# Catalogo Documental - Unidad Administrativa (Semana 6 DevOps)

Solucion local compuesta por `frontend` (Nginx en puerto 8080) y `api` (Flask en puerto interno 5000) dentro de la red `app_net` de Docker Compose.

## Ejecucion local
1. Copiar `.env.example` a `.env` si deseas ajustar variables locales (`.env` esta excluido en `.gitignore`).
2. Ejecutar `docker compose config` para validar.
3. Ejecutar `docker compose up -d --build` para levantar los servicios.
4. Abrir `http://localhost:8080` en el navegador.
5. Detener con `docker compose down`.