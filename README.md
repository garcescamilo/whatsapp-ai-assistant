Asistente Inteligente para WhatsApp con IA

Sistema desarrollado con Python y FastAPI que permite responder mensajes de WhatsApp utilizando inteligencia artificial, integración con Google Sheets y automatización mediante Twilio.

Características

 Integración con WhatsApp usando Twilio Sandbox
 Backend construido con FastAPI
 Respuestas inteligentes usando OpenAI
 Inventario conectado con Google Sheets
 Arquitectura separada por responsabilidades
 Procesamiento dinámico de mensajes
 Sistema preparado para futuras mejoras

 ¿Cómo funciona?
El usuario envía un mensaje por WhatsApp.
Twilio envía el mensaje al webhook de FastAPI.
La IA analiza el mensaje del usuario.
El sistema consulta el inventario almacenado en Google Sheets.
Se genera una respuesta natural y amigable.
El mensaje es enviado nuevamente al usuario por WhatsApp.
 Tecnologías utilizadas
Python
FastAPI
OpenAI API
Twilio API
Google Sheets API
gspread
LangChain
ngrok
 Arquitectura del proyecto
app/
│
├── main.py
├── ia.py
├── inventario.py
├── sheets.py
 Aprendizajes obtenidos

Durante este proyecto aprendí:

Creación de APIs REST con FastAPI
Integración de servicios externos
Uso de webhooks
Manejo de variables de entorno
Separación de responsabilidades
Integración de inteligencia artificial
Conexión con Google Sheets
Automatización de respuestas en WhatsApp
Importante

Este proyecto utiliza variables de entorno para proteger las API Keys y credenciales sensibles.

Archivos como .env y service_account.json no están incluidos en el repositorio.

 Futuras mejoras
Panel web administrativo
Memoria conversacional
Soporte para imágenes y audios
Integración con base de datos
Sistema multiusuario

Autor

Desarrollado como proyecto de aprendizaje y práctica de backend + IA.