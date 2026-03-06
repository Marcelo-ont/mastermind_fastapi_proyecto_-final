from typing import Union, Annotated
from fastapi import APIRouter, Response, status, Query, Path, HTTPException
from api.data import PortatilData
from api.utilidades import Portatil

portatildata = PortatilData()
router = APIRouter()

# Get portatiles
@router.get(
        "/portatiles/{id_portatil}",
        status_code=status.HTTP_200_OK,
        summary="Buscar portatil",
        description="Busca un portatil por su id_portatil")
async def read_portatil(
    id_portatil: Annotated[int, Path(description="Id entero de busqueda", ge=1)]
    ):
    portatil = await portatildata.get_portatil(id_portatil)
    if not portatil:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Portatil " + str(id_portatil) + " no encontrado"
        )
    return portatil

@router.get(
    "/todos_portatiles",
    status_code=status.HTTP_200_OK,
    summary="Traer todos portatiles",
    description="Trae todos los portatiles")
async def read_all_portatiles():
    return await portatildata.get_allPortatiles()

@router.get(
    "/portatiles",
    status_code=status.HTTP_200_OK,
    summary="Traer portatiles",
    description="Trae uno o varios o todos los portatiles")
async def read_portatiles(
    total: Annotated[int | None, Query(description="Total portatiles a devolver", ge=1)],
    skip: int = 0,
    todos: Union[bool, None] = None,
    filtro_nombre: Annotated[Union[str, None], Query(description="Filtro de busqueda", min_length=1, max_length=15)] = None
    ):
    if todos: return await portatildata.get_allPortatiles()
    return await portatildata.get_portatilesModelo(skip, total, filtro_nombre)

@router.get(
    "/precio_max",
    status_code=status.HTTP_200_OK,
    summary="Precio maximo de portatiles",
    description="Trae todos los portatiles que no pasen de un precio maximo")
async def read_max_price(precio_max: Annotated[int, Query(description="Precio maximo para devolver", ge=1)]):
    return await portatildata.get_portatilesPrecioMax(precio_max)

@router.get(
    "/so_portatil",
    status_code=status.HTTP_200_OK,
    summary="SO potatil",
    description="Trae todos los portatiles de un sistema operativo")
async def read_so(so: Annotated[str, Query(description="Trae el sistema operativo de los portatiles")]):
    return await portatildata.get_portatilesOS(so)

# Post portatil
@router.post(
    "/portatiles",
    status_code=status.HTTP_200_OK,
    summary="Escribir portatil",
    description="Escribe un portatil en el json")
async def write_portatil(portatil: Portatil):
    response = await portatildata.write_portatil(portatil)
    if not response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Portatil " + str(portatil) + " no encontrado"
        )
    return response

# Put portatil
@router.put(
    "/portatiles/{id_portatil}",
    status_code=status.HTTP_200_OK,
    summary="Actualiza portatil",
    description="Actualiza un portatil en el json")
async def update_portatil(id_portatil: Annotated[int, Path(description="Id entero de busqueda", ge=1)], portatil: Portatil):
    response = await portatildata.update_portatil(id_portatil, portatil)
    if not response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Portatil " + str(id_portatil) + " no encontrado"
        )
    return response

# Delete portatil
@router.delete(
    "/portatiles/{id_portatil}",
    status_code=status.HTTP_200_OK,
    summary="Elimina portatil",
    description="Elimina un portatil en el json")
async def delete_portatil(id_portatil: Annotated[int, Path(description="Id entero de busqueda", ge=1)]):
    response = await portatildata.delete_portatil(id_portatil)
    if not response:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Portatil" + str(id_portatil) + " no encontrado"
        )
    return response
