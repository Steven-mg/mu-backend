from fastapi import FastAPI
from .db.database import Base, engine
from .models import usuario, trabajador, raza, finca, estado_reproductivo, animal, documento_genetico, productos, productos_animal, registro_peso, tipo_servicio_salud, servicios_salud, usuario_finca, permiso_finca_usuario, ciclo_reproductivo, reporte, actividad_reciente, potrero, grupo_animal, animal_grupo, rotacion_potrero, estado_salud, historial_estado_salud, historial_estado_reproductivo, tipo_servicio_sexual, servicios_sexuales
from .routers import (
    user,
    productos,
    usuarios,
    trabajadores,
    razas,
    fincas,
    potreros,
    animales,
    documentos_geneticos,
    productos_animal,
    registros_peso,
    tipos_servicio_salud,
    servicios_salud as servicios_salud_router,
    usuario_finca as usuario_finca_router,
    permisos_finca_usuario,
    ciclos_reproductivos,
    reportes,
    actividades,
    grupos_animales,
    animal_grupo as animal_grupo_router,
    rotaciones_potreros,
    estados_salud,
    historiales_estado_salud,
    historiales_estado_reproductivo,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Guía Definitiva: Backend Súper Modular con FastAPI, SQLAlchemy y JWT",
    description="Estructura escalable con separación de responsabilidades.",
    version="5.0 - Definitiva",
)

app.include_router(user.router)
app.include_router(productos.router)
app.include_router(usuarios.router)
app.include_router(trabajadores.router)
app.include_router(razas.router)
app.include_router(fincas.router)
app.include_router(potreros.router)
app.include_router(animales.router)
app.include_router(documentos_geneticos.router)
app.include_router(productos_animal.router)
app.include_router(registros_peso.router)
app.include_router(tipos_servicio_salud.router)
app.include_router(servicios_salud_router.router)
app.include_router(usuario_finca_router.router)
app.include_router(permisos_finca_usuario.router)
app.include_router(ciclos_reproductivos.router)
app.include_router(reportes.router)
app.include_router(actividades.router)
app.include_router(grupos_animales.router)
app.include_router(animal_grupo_router.router)
app.include_router(rotaciones_potreros.router)
app.include_router(estados_salud.router)
app.include_router(historiales_estado_salud.router)
app.include_router(historiales_estado_reproductivo.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Super Modular FastAPI API (v5.0)"}
