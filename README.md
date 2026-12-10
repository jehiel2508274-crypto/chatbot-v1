
# Automatización Simple: Chatbot & Agente Virtual

## Chatbot v1.0.0

**Autor:** Jehiel Gabriel Hernández Contreras  
**Carrera:** Ingeniería en Inteligencia Artificial

## Descripción del proyecto

Este proyecto es una herramienta de automatización modular escrita en Python que combina un chatbot de consola con capacidades de web scraping y consulta de servicios externos.

Permite a los usuarios obtener información sobre precios de acciones y temperaturas actuales en diferentes ciudades del mundo mediante preguntas en lenguaje natural.

## Objetivos

- Desarrollar un chatbot interactivo utilizando Python.
- Identificar las intenciones del usuario.
- Consultar información mediante servicios externos.
- Implementar expresiones regulares.
- Procesar y limpiar las preguntas del usuario.
- Implementar el manejo de errores.
- Utilizar Git y GitHub para el control de versiones.

## Arquitectura del proyecto

El proyecto sigue un diseño modular basado en intenciones, lo que facilita la incorporación de nuevas funcionalidades.

```mermaid
graph TD
    A([Inicio]) --> B[Mostrar mensaje de bienvenida]
    B --> C[Recibir pregunta del usuario]
    C --> D{Desea salir?}
    D -- Si --> E([Fin])
    D -- No --> F{Identificar intencion}
    F -- Acciones --> G[Identificar empresa]
    F -- Clima --> H[Identificar ciudad]
    F -- Desconocida --> I[Mostrar mensaje de ayuda]
    G --> J[Consultar yfinance]
    H --> K[Consultar wttr.in]
    J --> L{Consulta exitosa?}
    K --> L
    L -- Si --> M[Mostrar resultado]
    L -- No --> N[Mostrar mensaje de error]
    M --> C
    N --> C
    I --> C
```

## Estructura del proyecto

```text
chatbot-v1/
├── funciones_agente/
│   ├── __init__.py
│   ├── obtener_clima.py
│   └── obtener_precio_accion.py
├── utils/
│   └── sanitizar.py
├── agente_selenium.py
├── main.py
├── prueba_selenium.py
├── test_chatbot.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Detalles de la arquitectura

### Modularidad

Cada función del chatbot se encuentra en un archivo independiente, permitiendo desarrollar, modificar y probar las funcionalidades de manera organizada.

### Detección de intenciones

El archivo main.py utiliza expresiones regulares para identificar si el usuario desea consultar el clima, el precio de una acción o finalizar la conversación.

### Sanitización

El archivo sanitizar.py permite limpiar las preguntas del usuario, eliminar acentos, signos de interrogación y palabras innecesarias para identificar correctamente el nombre de una empresa.

### Servicios externos

- yfinance: consulta de precios de acciones.
- wttr.in: consulta de temperaturas.
- Selenium: automatización de navegadores web.
- Requests: realización de solicitudes HTTP.

## Requisitos

- Python
- Git
- Visual Studio Code
- Google Chrome para Selenium
- Conexión a Internet

## Librerías utilizadas

- selenium
- webdriver-manager
- requests
- yfinance
- re
- unicodedata

## Instalación y configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/jehiel2508274-crypto/chatbot-v1.git
```

### 2. Entrar al directorio

```bash
cd chatbot-v1
```

### 3. Crear el entorno virtual

```powershell
python -m venv .venv
```

### 4. Activar el entorno virtual en Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

Si PowerShell bloquea la ejecución de scripts, utilizar:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Después, activar nuevamente el entorno virtual:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Activación en Linux o macOS

```bash
source .venv/bin/activate
```

### 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

En caso de problemas con Selenium:

```bash
pip install selenium webdriver_manager
```

## Ejecución del chatbot

Para iniciar el chatbot desde la terminal:

```bash
python main.py
```

Para ejecutar el agente Selenium:

```bash
python agente_selenium.py
```

## Funcionamiento del chatbot

1. El programa muestra un mensaje de bienvenida.
2. El usuario escribe una pregunta.
3. El chatbot identifica la intención.
4. Se procesa y limpia el texto.
5. Se identifica la empresa o ciudad.
6. Se consulta el servicio correspondiente.
7. Se muestra el resultado.
8. El chatbot espera una nueva pregunta.

## Ejemplos de funcionamiento

### Consulta de acciones

```text
--> ¿Cuál es el precio de una acción de Microsoft?

>>> El último precio disponible de la acción de Microsoft (MSFT) es $451.42.
```

```text
--> Precio de acción de Apple

>>> El último precio disponible de la acción de Apple (AAPL) es $346.64.
```

### Consulta de temperatura

```text
--> ¿Cuál es la temperatura actual en Guadalajara?
```

El chatbot consulta el servicio meteorológico y muestra la temperatura disponible.

Los valores de los ejemplos son ilustrativos y pueden cambiar según la fecha y hora de consulta.

### Finalizar conversación

```text
--> salir

>>> ¡Hasta luego!
```

## Empresas disponibles

| Empresa | Símbolo bursátil |
|---------|------------------|
| Microsoft | MSFT |
| Apple | AAPL |
| Google | GOOGL |
| Amazon | AMZN |
| Meta | META |
| Netflix | NFLX |
| NVIDIA | NVDA |

También se pueden consultar otros símbolos bursátiles válidos.

## Mejoras realizadas

- Mejor procesamiento del lenguaje natural.
- Eliminación de acentos.
- Eliminación de signos de interrogación.
- Reconocimiento de diferentes formas de preguntar.
- Mejora en la presentación de respuestas.
- Validación de símbolos bursátiles.
- Manejo de errores de conexión.
- Mejora en la identificación de ciudades.
- Configuración del entorno virtual en Windows.
- Ampliación de la documentación del proyecto.

## Manejo de errores

El chatbot contempla diferentes situaciones:

- Preguntas no reconocidas.
- Empresas o símbolos bursátiles incorrectos.
- Problemas de conexión a Internet.
- Errores de los servicios externos.
- Interrupción del programa mediante Ctrl+C.

## Pruebas del chatbot

Las pruebas propuestas para verificar el funcionamiento son:

| Consulta | Resultado esperado |
|----------|-------------------|
| Precio de Microsoft | Mostrar cotización |
| Precio de Apple | Mostrar cotización |
| Temperatura en Xalapa | Mostrar temperatura |
| Temperatura en Guadalajara | Mostrar temperatura |
| Empresa desconocida | Mostrar mensaje de error |
| Pregunta no reconocida | Mostrar mensaje de ayuda |
| Salir | Finalizar el programa |

## Limitaciones

- El chatbot necesita conexión a Internet.
- Los precios corresponden a la última cotización disponible.
- Los servicios externos pueden presentar fallas.
- Se recomienda consultar una empresa o ciudad por pregunta.
- El reconocimiento de lenguaje natural está limitado a las expresiones programadas.

## Escalabilidad del proyecto

En futuras versiones se podrían implementar las siguientes mejoras:

- Integración con modelos de inteligencia artificial.
- Incorporación de nuevas funciones.
- Consulta de noticias.
- Consulta de varias empresas simultáneamente.
- Traducción de textos.
- Interfaz gráfica.
- Aplicación web.
- Historial de conversaciones.
- Integración con bases de datos.
- Reconocimiento de voz.

## Conclusión

El desarrollo de este chatbot permite aplicar conocimientos de programación en Python, automatización, expresiones regulares, procesamiento de lenguaje natural y consulta de servicios externos.

La estructura modular facilita el mantenimiento del código y permite incorporar nuevas funcionalidades en futuras versiones.

Además, el uso de Git y GitHub permite administrar los cambios realizados durante el desarrollo del proyecto.

## Créditos

Proyecto desarrollado a partir del repositorio original:

https://github.com/mendiolaleonel2002-debug/automatizaci-n_simple

## Autor

Jehiel Gabriel Hernández Contreras

Ingeniería en Inteligencia Artificial

Diciembre de 2026

## Versión

Chatbot v1.0.0
