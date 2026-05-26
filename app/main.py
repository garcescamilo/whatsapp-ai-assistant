from fastapi import FastAPI
from fastapi import Form
from fastapi.responses import Response

from twilio.twiml.messaging_response import MessagingResponse

from app.ia import detectar_categoria
from app.ia import generar_respuesta

from app.inventario import buscar_productos

app = FastAPI()



@app.post("/bot")
async def whatsapp_bot(Body: str = Form(...)):


    texto_usuario = Body

    print("Mensaje recibido:", texto_usuario)


    categoria_usuario = detectar_categoria(texto_usuario)

    print("IA detectó:", categoria_usuario)

    productos_encontrados = buscar_productos(categoria_usuario)

    if productos_encontrados:

        respuesta_ia = generar_respuesta(
            texto_usuario,
            productos_encontrados
        )

    else:

        respuesta_ia = (
            "Lo siento "
            "No encontré productos relacionados."
        )


    response = MessagingResponse()

    response.message(respuesta_ia)


    return Response(
        content=str(response),
        media_type="application/xml"
    )