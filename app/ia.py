from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

# 🤖 Modelo IA
chat_model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7
)

# 🔍 Detectar categoria 
def detectar_categoria(texto):

    prompt = f"""
    Analiza el mensaje del usuario.

    Detecta qué categoría de producto está buscando.

    Categorías disponibles:
    - Computador
    - Celular
    - Tablet

    Mensaje:
    "{texto}"

    Responde SOLO con el nombre exacto
    de la categoría.
    """

    respuesta = chat_model.invoke([
        HumanMessage(content=prompt)
    ])

    return respuesta.content.strip()


def generar_respuesta(texto_usuario, productos):

    lista_productos = ""

    for producto in productos:

        lista_productos += f"""
        Producto: {producto['Producto']}
        Marca: {producto['Marca']}
        Precio: {producto['Precio (COP)']}

        """

    prompt = f"""
    Eres un vendedor amable y profesional.

    El cliente dijo:
    "{texto_usuario}"

    Estos son los productos disponibles:

    {lista_productos}

    Responde de forma natural,
    amigable y corta.

    Recomienda los productos al cliente.
    """

    respuesta = chat_model.invoke([
        HumanMessage(content=prompt)
    ])

    return respuesta.content