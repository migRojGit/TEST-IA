@echo off
REM Script de verificación para Windows
REM Verifica que todo esté funcionando correctamente

echo.
echo ============================================
echo 🔍 VERIFICACION DEL SISTEMA RAG
echo ============================================
echo.

REM Colores para Windows (limitados)
set "OK=[32mOK[0m"
set "ERROR=[31mERROR[0m"
set "INFO=[34mINFO[0m"

echo %INFO% Verificando pre-requisitos...
echo.

REM Verificar Docker
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo %ERROR% Docker no está instalado o no está en PATH
    echo        Instala Docker Desktop desde https://docker.com
    pause
    exit /b 1
) else (
    echo %OK% Docker instalado correctamente
)

REM Verificar Docker Compose
docker-compose --version >nul 2>&1
if %errorlevel% neq 0 (
    echo %ERROR% Docker Compose no está disponible
    pause
    exit /b 1
) else (
    echo %OK% Docker Compose disponible
)

REM Verificar archivo .env
if not exist ".env" (
    echo %ERROR% Archivo .env no encontrado
    echo        Copia env.example a .env y agrega tu OPENAI_API_KEY
    if exist "env.example" (
        echo        Copiando env.example a .env...
        copy env.example .env
        echo        ¡EDITA .env y agrega tu OPENAI_API_KEY!
    )
    pause
    exit /b 1
) else (
    echo %OK% Archivo .env encontrado
)

REM Verificar OPENAI_API_KEY en .env
findstr /C:"OPENAI_API_KEY=" .env | findstr /V /C:"OPENAI_API_KEY=$" | findstr /V /C:"OPENAI_API_KEY=tu_clave" >nul
if %errorlevel% neq 0 (
    echo %ERROR% OPENAI_API_KEY no configurada en .env
    echo        Edita .env y agrega: OPENAI_API_KEY=tu_clave_real
    pause
    exit /b 1
) else (
    echo %OK% OPENAI_API_KEY configurada
)

REM Verificar directorio RESOURCES
if not exist "RESOURCES" (
    echo %ERROR% Directorio RESOURCES no existe
    mkdir RESOURCES
    echo        Directorio RESOURCES creado
    echo        ¡Agrega al menos un archivo PDF!
    pause
    exit /b 1
)

REM Verificar archivos PDF
dir RESOURCES\*.pdf >nul 2>&1
if %errorlevel% neq 0 (
    echo %ERROR% No se encontraron archivos PDF en RESOURCES\
    echo        Agrega al menos un archivo PDF al directorio RESOURCES\
    pause
    exit /b 1
) else (
    echo %OK% Archivos PDF encontrados en RESOURCES\
)

echo.
echo ============================================
echo 🔧 VERIFICACION DE SERVICIOS
echo ============================================
echo.

echo %INFO% Verificando si los servicios ya están corriendo...
docker-compose ps | findstr "chroma_server" >nul
if %errorlevel% equ 0 (
    echo %OK% Servicios ya están corriendo
    goto :check_services
) else (
    echo %INFO% Construyendo servicios...
    docker-compose build
    if %errorlevel% neq 0 (
        echo %ERROR% Error al construir servicios
        pause
        exit /b 1
    )
    echo %OK% Servicios construidos correctamente
    
    echo %INFO% Iniciando servicios...
    docker-compose up -d
    if %errorlevel% neq 0 (
        echo %ERROR% Error al iniciar servicios
        pause
        exit /b 1
    )
)

:check_services
echo %INFO% Esperando que los servicios estén listos...
timeout /t 10 /nobreak >nul

echo %INFO% Verificando estado de contenedores...
docker-compose ps

echo.
echo %INFO% Verificando conectividad de Chroma server...
timeout /t 5 /nobreak >nul

REM Verificar Chroma con curl (si está disponible)
curl --version >nul 2>&1
if %errorlevel% equ 0 (
    curl -s http://localhost:8000/api/v1/heartbeat >nul
    if %errorlevel% equ 0 (
        echo %OK% Chroma server responde en puerto 8000
    ) else (
        echo %ERROR% Chroma server no responde
        echo        Verificando logs de Chroma...
        docker-compose logs --tail=10 chroma-server
    )
) else (
    echo %INFO% curl no disponible, omitiendo test de conectividad
    echo        Puedes verificar manualmente: http://localhost:8000/api/v1/heartbeat
)

echo.
echo ============================================
echo 📊 ESTADO DEL SISTEMA
echo ============================================
echo.

echo %INFO% Logs recientes de la aplicación:
docker-compose logs --tail=15 rag-app

echo.
echo %INFO% Estado de recursos:
docker stats --no-stream --format "table {{.Container}}\t{{.CPUPerc}}\t{{.MemUsage}}" 2>nul

echo.
echo ============================================
echo ✅ VERIFICACION COMPLETADA
echo ============================================
echo.

echo Para usar la aplicación:
echo   1. docker-compose up (si no está corriendo)
echo   2. Selecciona opción 1 para modo interactivo
echo   3. Haz preguntas sobre tu PDF
echo.
echo Para ver logs en tiempo real:
echo   docker-compose logs -f rag-app
echo.
echo Para detener servicios:
echo   docker-compose down
echo.

pause
