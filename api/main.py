import uvicorn
from fastapi import FastAPI
from starlette.exceptions import HTTPException as StarletteHTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from api.docs import tags_metadata
from api.rutas import router as portatiles_rutas

# Objeto app de fastapi
app = FastAPI(
    title="Portatiles",
    description="Portatiles que salieron en 2023 y 2024",
    version="0.0.1",
    contact={
        "name":"Marcelo Ontiveros",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
    openapi_tags=tags_metadata
)

# Excepciones de errores
@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"error":exc.detail},
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request, exc):
    #Conversion dict
    errorDict=eval(str(exc))
    #Manejamos diferentes códigos
    if(errorDict[0]['type']=='greater_than_equal'):
        codigoError=422
    else:
        codigoError = 404
    return JSONResponse(
        status_code=codigoError,
        content={
            "error":errorDict[0]['msg'],
            "datoEnviado":errorDict[0]['input']
        },
    )

# Default
@app.get("/")
def read_root():
    return {"root": "Bienvenido"}

# Routers
app.include_router(portatiles_rutas, tags=["portatiles"] )

# Debuging
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
