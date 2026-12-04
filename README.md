# Proyecto de Tópicos Avanzados de Programación

Aplicación de escritorio multiplataforma (Windows, macOS, Linux) que consiste en dos paneles (columnas) principales. El primer panel contiene pequeños componentes con funcionalidades básicas tal que al presionarlos, el segundo panel muestra el código fuente del componente.

<div align="center">
    <img src=".github/assets/main-screen.png" alt="Pantalla principal, apertura de la aplicación" width="720"/>
    <p align="center">
	    <em>Pantalla principal</em>
    </p>
    <br>
</div>

<div align="center">
    <img src=".github/assets/rubik-widget.png" alt="Componente del Solucionador del cubo Rubik" width="720"/>
    <p align="center">
	    <em>Componente del Solucionador de cubo Rubik</em>
	</p>
	<br>
</div>

<div align="center">
    <img src=".github/assets/code-column-screen.png" alt="Panel derecho de código fuente" width="720"/>
	<p align="center">
		<em>Panel derecho con código fuente impreso</em>
	</p>
	<br>
</div>

## Documentación

### Capacidades del proyecto

La aplicación tiene dos funciones principales: mostrar componentes (en un panel izquierdo) y la de su código fuente (en el panel derecho). Los componentes se basan en mostrar un ícono y debajo de este, un botón que puede dar lugar a una animación o a una implementación de mini-aplicación. Mientras el panel de código fuente, muestra el código con el que fue construido cada componente y esto solo ocurre cuando se interactúa con cada uno de ellos. Además, cuenta una barra horizontal ubicado en la zona inferior que incluye botones para limpiar el panel de código, minimizar o hacer _fullscreen_ y salir de la aplicación.

Hay un total de 15 componentes de los cuales 9 generan únicamente una animación que afecta su ícono, 3 son mini-aplicaciones (animación de _sunflower_, cronómetro, solucionador de cubo Rubik), uno activa una canción, otro cambia las tonalidades del fondo de la aplicación principal, y el restante solo muestra la hora y fecha actuales.

### Requisitos

> [!IMPORTANT]
> Se realizará el empaquetado de la aplicación para cada uno de los SSOO objetivos y también se dará a conocer las particularidades de la instalación de cada binario o archivo instalable.

### Instalación y configuración

> [!NOTE]
> Véase la sección de **Requisitos**.

### Flujo de la aplicación

```mermaid
sequenceDiagram
    actor Usuario
    participant UI as Interfaz Flet
    participant Grid as Grid de componentes
    participant Componente as Componentes
    participant Fuente as Panel de código
    participant Barra as Barra inferior

    Usuario->>Grid: Selecciona un componente
    Grid->>Componente: Ejecuta el evento al presionar el botón
    Componente->>Componente: Actualiza animación o abre diálogo
    Componente->>Fuente: Envía lector de código fuente
    Fuente-->>Usuario: Muestra el código fuente

    alt Limpiar
        Usuario->>Barra: Pulsa limpiar
        Barra->>Fuente: Restablece el mensaje inicial
    else Pantalla completa
        Usuario->>Barra: Pulsa pantalla completa
        Barra->>UI: Activa o sale de pantalla completa
    else Cerrar
        Usuario->>Barra: Pulsa salir
        Barra->>UI: Destruye la ventana
    end
```

### Tecnologías utilizadas

- Python 3.14+
- Python frameworks:
    - `flet` >= 1.1.2
    - `kociemba` >= 1.2.1
    - `numpy` >= 2.2.6
    - `opencv-python` >= 5.0.0.93
    - `opencv-python-headless` >= 5.0.0.93
- Python package and project manager `uv`.
- GitHub (website and `gh`)
- Git.
- Development (and target) enviroment:
    - Windows
    - macOS
    - Linux

### Arquitectura y Decisión de Diseño

```mermaid
flowchart TD
    Usuario[Usuario] --> Flet[Flet UI]

    subgraph App[Aplicación]
        Flet --> Main[src/main.py]
        Main --> PanelIzq[Panel izquierdo]
        Main --> PanelDer[Panel de código fuente]
        Main --> Barra[Barra inferior]
        PanelIzq --> Widgets[src/widgets.py]
        Main --> Layout[src/layout.py]
        Main --> Shimmer[src/shimmer.py]
        Layout --> Metrics[ScreenMetrics / GridLayout]
        Layout --> Palettes[PALETTES / Palette]
        Shimmer --> Ciclo[Shimmer de inicio y cierre]
    end

    subgraph WidgetSet[Widgets]
        Widgets --> Animaciones[Animaciones y controles visuales]
        Widgets --> Sunflower[Girasol]
        Widgets --> Timer[Cronómetro]
        Widgets --> Audio[Reproducción de audio]
        Widgets --> Paleta[Paleta de colores]
        Widgets --> Reloj[Fecha y hora]
        Widgets --> RubikComponente[Entrada al cubo Rubik]
    end

    RubikComponente --> RubikUI[Interfaz Rubik]
    RubikUI --> Estado[RubikCubeState]
    RubikUI --> Kociemba[Kociemba]
    RubikUI --> Camara[Captura de cámara]
    Camara --> OpenCV[OpenCV]
    Camara --> NumPy[NumPy]
    RubikUI --> Sonidos[Generación y reproducción de WAV]

    Animaciones --> PanelDer
    Sunflower --> PanelDer
    Timer --> PanelDer
    Audio --> PanelDer
    Paleta --> PanelDer
    Reloj --> PanelDer
    RubikComponente --> PanelDer

    Barra --> Limpiar[Limpiar código]
    Barra --> Pantalla[Pantalla completa]
    Barra --> Cerrar[Cerrar aplicación]
```

## Roadmap

### 2026, Nov-Dic
- [ ] Ajuste estético de la interfaz en los SSOO objetivos.
- [ ] Arreglo de _bugs_ o mejora en las animaciones de componentes.
- [ ] Empaquetado de la aplicación:
    - [ ] Archivo `.exe` para Windows.
    - [ ] Archivo `.app` o `.pkg` para macOS.
    - [ ] Archivo `.rpm` o `.AppImage` para Linux.

## Licencia

El código se publica bajo licencia MIT. Consulta el documento [LICENSE](LICENSE).

## Autores

Proyecto desarrollado por:
- [Fernando Trejo](https://github.com/Fernatego)
- [Luis Jiménez](https://github.com/luis2406perez-pixel)
- [Manuel Cima](https://github.com/ManuelCima889)
- [Rosendo Camal](https://github.com/rosendocamal)