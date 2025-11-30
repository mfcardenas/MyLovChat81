# MyLovChat81

## Arquitectura propuesta

```
[Frontend (React)] --peticiones--> [Backend API (FastAPI)] --consulta--> [Almacén vectorial (Milvus)]
           |                                   |
           |                                   '---> [Servicio Ollama] (generación de texto)
           '--flujos de UI<-----------------------'
```

- **Frontend**: cliente web SPA que gestiona sesión, carga de documentos y visualización de resultados.
- **Backend**: orquestador que expone endpoints REST, coordina inserciones/consultas en el almacén vectorial y delega generación en Ollama.
- **Almacén vectorial**: Milvus en modo standalone para almacenar y recuperar embeddings.
- **Servicio Ollama**: endpoint para servir modelos LLM locales y generar respuestas a partir de prompts enriquecidos con contexto recuperado.

## Selección de frameworks
- **Backend: FastAPI** porque ofrece validación declarativa con Pydantic, documentación automática de endpoints y buen rendimiento asíncrono para orquestar consultas a Milvus y llamadas a Ollama.
- **Frontend: React** por su ecosistema maduro de componentes y hooks, amplia documentación, y facilidad para integrar clientes de streaming/long polling para mostrar respuestas progresivas del modelo.

## Despliegue con contenedores
El archivo `docker-compose.yml` orquesta los cuatro servicios esenciales. Los contenedores de frontend y backend asumen la existencia de Dockerfiles en sus respectivos directorios (`./frontend` y `./backend`).

- **frontend**: construye una SPA React y la sirve en el puerto `3000`, con la URL del backend inyectada mediante `VITE_API_URL`.
- **backend**: expone la API FastAPI en el puerto `8000`, configurada para conectarse a Milvus y Ollama mediante variables de entorno.
- **vectorstore**: ejecuta Milvus en modo standalone con persistencia en `./data/milvus` y expone los puertos `19530` (gRPC) y `9091` (HTTP/REST).
- **ollama**: levanta el servicio Ollama con soporte para modelos locales y expone el puerto `11434` para peticiones de generación.

Para levantar el stack completo:

```bash
docker compose up -d --build
```
