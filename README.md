# Sistema ITSM: Clasificador de tickets (AI) - mi-proyecto

Este repositorio contiene una plantilla full-stack para un sistema que recibe descripciones de incidentes en lenguaje natural y las clasifica/prioriza usando una simulación de servicio AI.

Resumen rápido
- Backend: Python + FastAPI
- Frontend: React (Vite) con Axios
- Comunicación: REST JSON

Estructura principal

/mi-proyecto
- /backend
  - main.py                 -> FastAPI app y configuración CORS
  - /routes
    - ticket.py             -> Endpoint POST /analyze-ticket
  - /services
    - ai_service.py         -> Lógica simulada de clasificación AI
  - /models
    - schemas.py            -> Modelos Pydantic Request/Response
  - /db
    - client.py             -> Placeholder para persistencia en memoria
  - requirements.txt       -> Dependencias backend

- /frontend
  - package.json            -> Dependencias y scripts (Vite)
  - index.html
  - main.jsx                -> Punto de entrada que monta App
  - App.jsx                 -> Componente principal
  - /src
    - /components
      - TicketForm.jsx      -> Formulario para enviar descripción
      - TicketTable.jsx     -> Tabla que muestra clasificación y ordena por prioridad
    - /services
      - api.js              -> Llamada HTTP a /analyze-ticket (axios)
    - styles.css            -> Estilos básicos

Qué hace el sistema
-------------------
1. El usuario escribe una descripción del incidente en el frontend.
2. El frontend envía un POST a `http://localhost:8000/analyze-ticket` con el JSON { "description": "..." }.
3. El backend recibe la petición y la valida con Pydantic.
4. `ai_service.simulate_ai_classification` procesa el texto (heurística simulada) y devuelve:
   - categoria, subcategoria, impacto, urgencia, prioridad (P1–P4), respuesta_sugerida, justificacion
5. El frontend muestra el resultado en la tabla y ordena por prioridad (P1 primero).

Cómo funciona la lógica AI (simulada)
------------------------------------
- La función `simulate_ai_classification` usa reglas heurísticas simples:
  - Busca palabras clave en la descripción para asignar categoría y subcategoría.
  - Detecta palabras como "cae", "no responde", "urgente" para identificar impacto y urgencia.
  - Calcula `prioridad` a partir de una tabla (impacto + urgencia -> P1..P4).
  - Genera una `respuesta_sugerida` y `justificacion` en texto explicativo.

Esta simulación es un placeholder. Para producción deberías integrar un modelo real (OpenAI, LLM local, o servicio ML) y reemplazar `ai_service.py`.

Cómo ejecutar localmente (PowerShell en Windows)
-----------------------------------------------
1) Backend

- Crear un virtualenv e instalar dependencias:

```powershell
cd "c:\Users\Mathias\Desktop\NTT DATA\mi-proyecto\backend"
python -m venv .venv; .\.venv\Scripts\Activate;
pip install -r requirements.txt
```

- Ejecutar el backend con uvicorn:

```powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

El backend quedará escuchando en http://localhost:8000. Puedes probar la API desde http://localhost:8000/docs (Swagger UI).

2) Frontend

- Instalar dependencias y ejecutar Vite:

```powershell
cd "c:\Users\Mathias\Desktop\NTT DATA\mi-proyecto\frontend"
npm install
npm run dev
```

- Abre el navegador en la URL que indique Vite (por defecto http://localhost:5173). El frontend hará llamadas a http://localhost:8000/analyze-ticket.

Notas importantes
- CORS ya está habilitado en `backend/main.py` para permitir peticiones desde Vite y localhost.
- Los modelos Pydantic están en `backend/models/schemas.py`.
- El `ai_service.py` es el lugar a reemplazar para conectar con un modelo real de ML/AI.

Diagrama de arquitectura (texto)
--------------------------------
Frontend (React/Vite)
  -> POST /analyze-ticket  (JSON)  ->  Backend (FastAPI)
                                              |
                                              -> ai_service.py (simula LLM)
                                              -> db/client.py (persistencia temporal opcional)

Siguientes pasos sugeridos
- Integrar un modelo AI real en `backend/services/ai_service.py`.
- Añadir validación y logging en backend.
- Agregar persistencia real (Postgres) y migraciones.
- Añadir pruebas unitarias para endpoints y componentes React.

