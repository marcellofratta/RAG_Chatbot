# RAG CHATBOT

## Descripcion:
Proyecto para ampliar conocimientos y aprender a programar basado en el conocimiento empirico. Es un chatbot el cual se le hacen preguntas sobre documentos y responde

## Pasos para instalacion:
1. Hacer pull request del repo en GitHub: ```git clone <link_del_proyecto>```
2. Crear .venv en la raiz del repo: ```python -m venv .venv```
3. Activar el entorno virtual: ```source .venv/bin/activate```
4. Instalar requerimientos del proyecto desde requirements.txt: ```pip install -r requirements.txt```
5. Usar variables del .env.example en .env y declararlas
6. Crear contenedor de Docker y correr base de datos: ```docker compose up -d```

## Pruebas:
1. Levantar servidor para la app: ```uvicorn app.main:app --reload```
2. Probar endpoint de la app, esperando la respuesta {'status':'ok'}: ```localhost:8000/health```