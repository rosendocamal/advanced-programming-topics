// =====================================================================
//  Informe en formato IEEE — compilar con:  typst compile paper.typ
//  Tipografía: Times New Roman (alternativas: Liberation Serif / Libertinus Serif)
//  No requiere paquetes externos; todas las gráficas y diagramas se
//  generan de forma nativa en Typst.
// =====================================================================

// ---------------------------------------------------------------------
//  DATOS INSTITUCIONALES — completar los campos; los campos vacíos se
//  omiten automáticamente del bloque de autores y de las tablas.
// ---------------------------------------------------------------------
#let uni = (
  universidad: "Universidad Aztlán",
  facultad: "",
  departamento: "",
  programa: "",
  materia: "Tópicos Avanzados de Programación",
  profesor: "José Noé Pool Ay",
  ciudad: "Playa del Carmen",
  pais: "México",
)

#let members = (
  (name: "Fernando Trejo", github: "Fernatego", id: "", email: ""),
  (name: "Luis Jiménez", github: "luis2406perez-pixel", id: "", email: ""),
  (name: "Manuel Cima", github: "ManuelCima889", id: "", email: ""),
  (name: "Rosendo Camal", github: "rosendocamal", id: "", email: ""),
)

#let paper-title = [Aplicación de escritorio multiplataforma de widgets interactivos con visualización de código fuente en tiempo real]

// ---------------------------------------------------------------------
//  Paleta (ranuras categóricas 1–2 de la paleta de referencia validada)
// ---------------------------------------------------------------------
#let c-blue = rgb("#257de0")
#let c-orange = rgb("#f47230")
#let c-ink = rgb("#191919")
#let c-mute = rgb("#666666")
#let c-grid = rgb("#d9d9d9")

// ---------------------------------------------------------------------
//  Página, texto y párrafo (maquetación IEEE de conferencia)
// ---------------------------------------------------------------------
#set document(title: "Proyecto de Tópicos Avanzados de Programación", author: members.map(m => m.name))
#set page(
  paper: "us-letter",
  margin: (x: 0.625in, top: 0.75in, bottom: 1in),
  columns: 2,
  numbering: none,
)
#set columns(gutter: 0.25in)
#set text(font: ("Times New Roman", "Liberation Serif", "Libertinus Serif"), size: 10pt, lang: "es")
#set par(justify: true, leading: 0.52em, spacing: 0.52em, first-line-indent: 1em)

#set heading(numbering: (..n) => {
  let p = n.pos()
  if p.len() == 1 { numbering("I.", p.first()) }
  else if p.len() == 2 { numbering("A.", p.at(1)) }
  else { numbering("1)", p.at(2)) }
})

#show heading.where(level: 1): it => {
  set align(center)
  set text(size: 10pt, weight: "regular")
  block(above: 1.1em, below: 0.7em, sticky: true)[
    #if it.numbering != none {
      numbering(it.numbering, ..counter(heading).at(it.location()))
      h(0.5em)
    }
    #upper(it.body)
  ]
}
#show heading.where(level: 2): it => {
  set text(size: 10pt, weight: "regular", style: "italic")
  set par(first-line-indent: 0pt)
  block(above: 0.9em, below: 0.5em, sticky: true)[
    #if it.numbering != none {
      numbering(it.numbering, ..counter(heading).at(it.location()))
      h(0.5em)
    }
    #it.body
  ]
}

#show raw: set text(font: ("DejaVu Sans Mono", "Liberation Mono"), size: 8pt)
#show link: set text(fill: rgb("#1a4f9c"))

// Figuras y tablas
#set figure(supplement: [Fig.], gap: 0.6em)
#show figure.where(kind: table): set figure(supplement: [Tabla], numbering: "I")
#show figure.where(kind: table): set figure.caption(position: top)
#show figure.caption: it => {
  set text(size: 8pt)
  set par(first-line-indent: 0pt, justify: true)
  if it.kind == table {
    align(center)[
      #upper(it.supplement) #context numbering(it.numbering, ..it.counter.at(it.location())) \
      #smallcaps(it.body)
    ]
  } else {
    align(center)[
      #it.supplement #context numbering(it.numbering, ..it.counter.at(it.location())). #it.body
    ]
  }
}
#show figure.where(kind: table): set block(breakable: false)
#show figure: set block(above: 1em, below: 1em)

#let rule-table(columns, ..cells) = {
  set text(size: 8pt)
  set par(justify: false, first-line-indent: 0pt)
  table(
    columns: columns,
    stroke: none,
    inset: (x: 3pt, y: 2.5pt),
    align: left + horizon,
    table.hline(stroke: 0.8pt),
    ..cells,
    table.hline(stroke: 0.8pt),
  )
}
#let th(body) = table.cell(fill: none, text(weight: "bold", body))

// ---------------------------------------------------------------------
//  Utilidades de dibujo nativo
// ---------------------------------------------------------------------
#let arrowhead(from, to, size: 4pt, color: c-ink) = {
  let dx = to.at(0) - from.at(0)
  let dy = to.at(1) - from.at(1)
  let len = calc.sqrt(calc.pow(dx / 1pt, 2) + calc.pow(dy / 1pt, 2)) * 1pt
  let ux = dx / len
  let uy = dy / len
  let bx = to.at(0) - ux * size
  let by = to.at(1) - uy * size
  let px = -uy * size * 0.45
  let py = ux * size * 0.45
  place(top + left, polygon(
    fill: color, stroke: none,
    (to.at(0), to.at(1)),
    (bx + px, by + py),
    (bx - px, by - py),
  ))
}

#let seg(a, b, stroke: 0.6pt + c-ink) = place(top + left, line(start: a, end: b, stroke: stroke))

#let arrow(a, b, stroke: 0.6pt + c-ink, color: c-ink) = {
  seg(a, b, stroke: stroke)
  arrowhead(a, b, color: color)
}

#let label-at(x, y, body, w: 80pt, alignment: center, size: 7pt, fill: c-ink, weight: "regular") = {
  let dx = if alignment == center { x - w / 2 } else if alignment == right { x - w } else { x }
  place(top + left, dx: dx, dy: y, box(width: w, align(alignment, text(size: size, fill: fill, weight: weight, body))))
}

#let node(x, y, w, h, body, fill: white, stroke: 0.7pt + c-ink, size: 7pt, bold: false) = {
  place(top + left, dx: x, dy: y, box(
    width: w, height: h, fill: fill, stroke: stroke, radius: 2pt, inset: 2pt,
    align(center + horizon, text(size: size, weight: if bold { "bold" } else { "regular" }, body)),
  ))
}

// Gráfica de barras horizontales: data = ((etiqueta, valor), ...)
#let hbar(data, maxv, ticks, w: 1.55in, rowh: 15pt, labw: 1.05in, color: c-blue, xlabel: "") = {
  let n = data.len()
  let H = n * rowh
  let top-pad = 4pt
  box(width: labw + w + 0.35in, height: H + top-pad + 24pt, {
    for t in ticks {
      let x = labw + w * t / maxv
      place(top + left, line(start: (x, top-pad), end: (x, top-pad + H), stroke: 0.4pt + c-grid))
      place(top + left, dx: x - 10pt, dy: top-pad + H + 2pt,
        box(width: 20pt, align(center, text(size: 7pt, fill: c-mute)[#t])))
    }
    place(top + left, line(start: (labw, top-pad), end: (labw, top-pad + H), stroke: 0.6pt + c-mute))
    for (i, row) in data.enumerate() {
      let y = top-pad + i * rowh
      place(top + left, dx: 0pt, dy: y + 2pt,
        box(width: labw - 5pt, height: rowh - 4pt, align(right + horizon, text(size: 7.5pt)[#row.at(0)])))
      let bw = w * row.at(1) / maxv
      if bw > 0pt {
        place(top + left, dx: labw, dy: y + 2.5pt,
          rect(width: bw, height: rowh - 5pt, fill: color, stroke: none, radius: (right: 2pt)))
      }
      place(top + left, dx: labw + bw + 3pt, dy: y + 2pt,
        box(height: rowh - 4pt, align(left + horizon, text(size: 7.5pt, weight: "bold")[#row.at(1)])))
    }
    place(top + left, dx: labw, dy: top-pad + H + 13pt,
      box(width: w, align(center, text(size: 7pt, fill: c-mute, xlabel))))
  })
}

// =====================================================================
//  BLOQUE DE TÍTULO (ocupa ambas columnas)
// =====================================================================
#let aff-lines = (
  uni.departamento,
  uni.facultad,
  uni.universidad,
  (uni.ciudad, uni.pais).filter(x => x != "").join(", "),
).filter(x => x != "")

#place(top + center, float: true, scope: "parent", clearance: 1.6em)[
  #set par(first-line-indent: 0pt, justify: false, leading: 0.5em)
  #align(center)[
    #text(size: 22pt)[#paper-title]
    #v(1.1em)
    #grid(
      columns: (1fr,) * members.len(),
      column-gutter: 6pt,
      ..members.map(m => align(center, text(size: 9.5pt)[
        #text(size: 11pt)[#m.name] \
        #for l in aff-lines [#emph(l) \ ]
        #if m.id != "" [Matrícula: #m.id \ ]
        #if m.email != "" [#m.email \ ]
        #link("https://github.com/" + m.github)[github.com/#m.github]
      ])),
    )
  ]
]

// =====================================================================
//  RESUMEN Y PALABRAS CLAVE
// =====================================================================
#{
  set text(size: 9pt, weight: "bold")
  set par(first-line-indent: 1em, leading: 0.5em)
  [_Resumen_—Aplicación de escritorio multiplataforma (Windows, macOS, Linux) que consiste en dos paneles (columnas) principales. El primer panel contiene pequeños componentes con funcionalidades básicas tal que, al presionarlos, el segundo panel muestra el código fuente del componente. Hay un total de 15 componentes: 9 generan únicamente una animación que afecta su ícono, 3 son mini-aplicaciones (animación de _sunflower_, cronómetro y solucionador de cubo Rubik), uno activa una canción, otro cambia las tonalidades del fondo de la aplicación principal y el restante solo muestra la hora y fecha actuales. Una barra horizontal inferior incluye botones para limpiar el panel de código, minimizar o hacer _fullscreen_ y salir de la aplicación. El proyecto está desarrollado en Python con Flet y utiliza `kociemba`, `numpy` y `opencv-python`; se gestiona con `uv`.]
  v(0.6em)
  [_Palabras clave_—aplicación de escritorio multiplataforma, Flet, Python, interfaz gráfica, solucionador de cubo Rubik, visualización de código fuente.]
}

// =====================================================================
= Introducción

#pad(left: 1.25cm)[
El proyecto es una aplicación de escritorio multiplataforma (Windows, macOS, Linux) que consiste en dos paneles (columnas) principales. El primer panel contiene pequeños componentes con funcionalidades básicas tal que, al presionarlos, el segundo panel muestra el código fuente del componente.
]

El presente documento se organiza como sigue. La Sección II presenta los datos institucionales y del equipo. La Sección III describe las capacidades del proyecto. La Sección IV trata los requisitos y la instalación. La Sección V detalla el flujo de la aplicación, la Sección VI enumera las tecnologías utilizadas y la Sección VII describe la arquitectura y las decisiones de diseño. La Sección VIII analiza el conjunto de componentes, la Sección IX presenta el _roadmap_ y la Sección X expone las conclusiones.

// =====================================================================
= Datos institucionales y del equipo

La @tab:inst resume el contexto académico del proyecto y la @tab:team presenta a los integrantes del equipo de desarrollo.

#let inst-rows = (
  ("Universidad", uni.universidad),
  ("Facultad", uni.facultad),
  ("Departamento", uni.departamento),
  ("Programa académico", uni.programa),
  ("Materia", uni.materia),
  ("Profesor", uni.profesor),
  ("Ciudad", uni.ciudad),
  ("País", uni.pais),
  ("Proyecto", [Proyecto de Tópicos Avanzados de Programación]),
  ("Licencia del código", [MIT]),
).filter(r => r.at(1) != "")

#figure(
  rule-table(
    (auto, 1fr),
    th[Campo], th[Valor],
    table.hline(stroke: 0.5pt),
    ..inst-rows.map(r => (r.at(0), r.at(1))).flatten(),
  ),
  caption: [Datos institucionales],
  kind: table,
) <tab:inst>

#let show-id = members.any(m => m.id != "")
#let show-mail = members.any(m => m.email != "")
#figure(
  rule-table(
    (auto, 1fr, ..if show-id { (auto,) } else { () }, ..if show-mail { (auto,) } else { () }),
    th[Nombre], th[GitHub],
    ..if show-id { (th[Matrícula],) } else { () },
    ..if show-mail { (th[Correo],) } else { () },
    table.hline(stroke: 0.5pt),
    ..members.map(m => (
      m.name,
      raw(m.github),
      ..if show-id { (m.id,) } else { () },
      ..if show-mail { (m.email,) } else { () },
    )).flatten(),
  ),
  caption: [Equipo de desarrollo],
  kind: table,
) <tab:team>

// =====================================================================
= Capacidades del proyecto

La aplicación tiene dos funciones principales: mostrar componentes (en un panel izquierdo) y la de su código fuente (en el panel derecho). Los componentes se basan en mostrar un ícono y, debajo de este, un botón que puede dar lugar a una animación o a una implementación de mini-aplicación. El panel de código fuente muestra el código con el que fue construido cada componente, y esto solo ocurre cuando se interactúa con cada uno de ellos. Además, cuenta con una barra horizontal ubicada en la zona inferior que incluye botones para limpiar el panel de código, minimizar o hacer _fullscreen_ y salir de la aplicación.

La @fig:main muestra la pantalla principal en la apertura de la aplicación, la @fig:rubik el componente del solucionador de cubo Rubik y la @fig:code el panel derecho con el código fuente impreso.

#figure(
  image("../.github/assets/main-screen.png", width: 100%),
  caption: [Pantalla principal, apertura de la aplicación.],
) <fig:main>

#figure(
  image("../.github/assets/rubik-widget.png", width: 100%),
  caption: [Componente del solucionador de cubo Rubik.],
) <fig:rubik>

#figure(
  image("../.github/assets/code-column-screen.png", width: 100%),
  caption: [Panel derecho con código fuente impreso.],
) <fig:code>

== Conjunto de componentes

Hay un total de 15 componentes. La @tab:comp los clasifica según su comportamiento.

#figure(
  rule-table(
    (1fr, auto, 1.6fr),
    th[Comportamiento], th[Cantidad], th[Descripción],
    table.hline(stroke: 0.5pt),
    [Animación de ícono], [9], [Animación que afecta únicamente su ícono],
    [Mini-aplicación], [3], [Animación de _sunflower_, cronómetro, solucionador de cubo Rubik],
    [Audio], [1], [Activa una canción],
    [Paleta de fondo], [1], [Cambia las tonalidades del fondo de la aplicación principal],
    [Reloj], [1], [Muestra la hora y fecha actuales],
    table.hline(stroke: 0.5pt),
    [*Total*], [*15*], [],
  ),
  caption: [Clasificación de los componentes de la aplicación],
  kind: table,
) <tab:comp>

// =====================================================================
= Requisitos e instalación

Se realizará el empaquetado de la aplicación para cada uno de los sistemas operativos objetivo y también se darán a conocer las particularidades de la instalación de cada binario o archivo instalable. Los requisitos y la instalación están, por tanto, ligados al hito de empaquetado del _roadmap_ (Sección IX).

#figure(
  rule-table(
    (auto, 1fr),
    th[Plataforma], th[Paquete previsto],
    table.hline(stroke: 0.5pt),
    [Windows], [`.exe`],
    [macOS], [`.app` o `.pkg`],
    [Linux], [`.rpm` o `.AppImage`],
  ),
  caption: [Paquetes instalables previstos por plataforma],
  kind: table,
) <tab:pkg>

// =====================================================================
= Flujo de la aplicación

La @fig:seq muestra la interacción entre el usuario y la aplicación. El usuario selecciona un componente del grid y, al presionar su botón, se ejecuta el evento correspondiente. El componente actualiza su animación o abre un diálogo y envía un lector de código fuente al panel de código, que muestra el código fuente al usuario. De forma independiente, la barra inferior ofrece tres acciones: limpiar (el panel de código restablece el mensaje inicial), pantalla completa (activa o sale de pantalla completa en la interfaz Flet) y cerrar (destruye la ventana).

#figure(
  scope: "parent",
  placement: top,
  {
    let W = 7.1 * 72pt
    let H = 312pt
    let names = ([Usuario], [Interfaz Flet], [Grid de componentes], [Componentes], [Panel de código], [Barra inferior])
    let n = names.len()
    let step = W / n
    let xs = range(n).map(i => step * (i + 0.5))
    box(width: W, height: H, {
      // Líneas de vida y encabezados
      for i in range(n) {
        let x = xs.at(i)
        node(x - 40pt, 0pt, 80pt, 16pt, names.at(i), fill: rgb("#eef3fb"), size: 7.5pt, bold: true)
        place(top + left, line(start: (x, 16pt), end: (x, H), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      }
      // Mensajes: (origen, destino, y, texto)
      let msg(a, b, y, t, dashed: false) = {
        let s = if dashed { (paint: c-ink, thickness: 0.6pt, dash: "dashed") } else { 0.6pt + c-ink }
        arrow((xs.at(a), y), (xs.at(b) + if b > a { -2pt } else { 2pt }, y), stroke: s)
        let mid = (xs.at(a) + xs.at(b)) / 2
        label-at(mid, y - 9pt, t, w: calc.abs(xs.at(b) - xs.at(a)) + 30pt, size: 6.8pt)
      }
      msg(0, 2, 38pt, "1. Selecciona un componente")
      msg(2, 3, 56pt, "2. Ejecuta el evento al presionar el botón")
      // Mensaje propio de Componentes
      let sx = xs.at(3)
      seg((sx, 76pt), (sx + 26pt, 76pt))
      seg((sx + 26pt, 76pt), (sx + 26pt, 90pt))
      arrow((sx + 26pt, 90pt), (sx + 2pt, 90pt))
      label-at(sx + 30pt, 77pt, "3. Actualiza animación o abre diálogo", w: 120pt, alignment: left, size: 6.8pt)
      msg(3, 4, 112pt, "4. Envía lector de código fuente")
      msg(4, 0, 130pt, "5. Muestra el código fuente", dashed: true)

      // Marco alt
      let fy = 146pt
      let fh = H - fy - 4pt
      place(top + left, dx: 4pt, dy: fy, rect(width: W - 8pt, height: fh, stroke: 0.6pt + c-mute, fill: none))
      place(top + left, dx: 4pt, dy: fy, rect(width: 20pt, height: 11pt, fill: rgb("#eef3fb"), stroke: 0.6pt + c-mute,
        align(center + horizon, text(size: 6.5pt, weight: "bold")[alt])))
      let sec(y, tag) = label-at(32pt, y, tag, w: 70pt, alignment: left, size: 6.8pt, fill: c-mute)
      sec(fy + 4pt, [\[Limpiar\]])
      msg(0, 5, fy + 26pt, "6. Pulsa limpiar")
      msg(5, 4, fy + 42pt, "7. Restablece el mensaje inicial")
      let y2 = fy + 52pt
      place(top + left, dx: 4pt, dy: y2, line(start: (0pt, 0pt), end: (W - 8pt, 0pt), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      sec(y2 + 4pt, [\[Pantalla completa\]])
      msg(0, 5, y2 + 26pt, "8. Pulsa pantalla completa")
      msg(5, 1, y2 + 42pt, "9. Activa o sale de pantalla completa")
      let y3 = y2 + 52pt
      place(top + left, dx: 4pt, dy: y3, line(start: (0pt, 0pt), end: (W - 8pt, 0pt), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      sec(y3 + 4pt, [\[Cerrar\]])
      msg(0, 5, y3 + 26pt, "10. Pulsa salir")
      msg(5, 1, y3 + 42pt, "11. Destruye la ventana")
    })
  },
  caption: [Diagrama de secuencia del flujo de la aplicación: interacción con los componentes y acciones de la barra inferior.],
) <fig:seq>

// =====================================================================
= Tecnologías utilizadas

Las tecnologías y los entornos de desarrollo y destino se enumeran en la @tab:tech.

#figure(
  rule-table(
    (auto, 1fr, auto),
    th[Categoría], th[Tecnología], th[Versión],
    table.hline(stroke: 0.5pt),
    [Lenguaje], [Python], [3.14+],
    [_Framework_ de Python], [`flet`], [≥ 1.1.2],
    [_Framework_ de Python], [`kociemba`], [≥ 1.2.1],
    [_Framework_ de Python], [`numpy`], [≥ 2.2.6],
    [_Framework_ de Python], [`opencv-python`], [≥ 5.0.0.93],
    [_Framework_ de Python], [`opencv-python-headless`], [≥ 5.0.0.93],
    [Herramienta], [`uv` (gestor de paquetes y proyectos de Python)], [—],
    [Herramienta], [GitHub (sitio web y `gh`)], [—],
    [Herramienta], [Git], [—],
    [Entorno], [Windows, macOS, Linux], [—],
  ),
  caption: [Tecnologías utilizadas],
  kind: table,
) <tab:tech>

Flet provee la interfaz gráfica #cite(<flet>), el paquete `kociemba` aporta el algoritmo de resolución del cubo Rubik #cite(<kociemba>), y OpenCV #cite(<opencv>) junto con NumPy #cite(<numpy>) se emplean en la captura de cámara del solucionador. La gestión de dependencias y del entorno se realiza con `uv` #cite(<uv>).

// =====================================================================
= Arquitectura y decisiones de diseño

La @fig:arch muestra la arquitectura. El usuario interactúa con la interfaz Flet, que carga el punto de entrada `src/main.py`. Este construye tres zonas: el panel izquierdo, el panel de código fuente y la barra inferior. El panel izquierdo se alimenta de `src/widgets.py`; `src/layout.py` proporciona `ScreenMetrics` y `GridLayout`, así como `PALETTES` y `Palette`; y `src/shimmer.py` implementa el _shimmer_ de inicio y cierre.

El módulo de _widgets_ agrupa las animaciones y controles visuales, el girasol, el cronómetro, la reproducción de audio, la paleta de colores, la fecha y hora y la entrada al cubo Rubik. Esta última abre su propia interfaz, que gestiona el estado del cubo (`RubikCubeState`), emplea Kociemba, realiza la captura de cámara con OpenCV y NumPy, y genera y reproduce archivos WAV. Todos los componentes, incluida la entrada al cubo Rubik, envían su código fuente al panel derecho, mientras que la barra inferior expone las acciones de limpiar código, pantalla completa y cerrar la aplicación.

#figure(
  scope: "parent",
  placement: top,
  {
    let W = 7.1 * 72pt
    let H = 338pt
    let app-fill = rgb("#eef3fb")
    let wid-fill = rgb("#fdf0e8")
    let rub-fill = rgb("#f2f2f2")
    let ax = 271pt   // borde izquierdo del grupo Aplicación
    let mono(t) = text(font: ("DejaVu Sans Mono", "Liberation Mono"), size: 6.4pt, t)
    box(width: W, height: H, {
      // --- Grupo Aplicación -----------------------------------------
      place(top + left, dx: ax, dy: 48pt, rect(width: 240pt, height: 174pt, stroke: (paint: c-blue, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(ax + 4pt, 49pt, [Aplicación], w: 60pt, alignment: left, size: 7pt, fill: c-blue, weight: "bold")
      node(ax + 95pt, 0pt, 50pt, 16pt, [Usuario], size: 7.5pt)
      node(ax + 95pt, 26pt, 50pt, 16pt, [Flet UI], fill: app-fill, size: 7.5pt)
      arrow((ax + 120pt, 16pt), (ax + 120pt, 26pt))
      node(ax + 98pt, 62pt, 64pt, 34pt, mono[src/main.py], fill: app-fill)
      arrow((ax + 120pt, 42pt), (ax + 130pt, 62pt))
      node(ax + 2pt, 62pt, 80pt, 34pt, [#mono[src/layout.py] \ ScreenMetrics, GridLayout, \ PALETTES, Palette], fill: app-fill, size: 6pt)
      node(ax + 178pt, 62pt, 60pt, 34pt, [#mono[src/shimmer.py] \ _shimmer_ de inicio \ y cierre], fill: app-fill, size: 6pt)
      arrow((ax + 98pt, 79pt), (ax + 82pt, 79pt))
      arrow((ax + 162pt, 79pt), (ax + 178pt, 79pt))
      node(ax + 2pt, 116pt, 70pt, 16pt, [Panel izquierdo], fill: app-fill)
      node(ax + 86pt, 116pt, 70pt, 16pt, [Panel de código], fill: app-fill)
      node(ax + 170pt, 116pt, 68pt, 16pt, [Barra inferior], fill: app-fill)
      arrow((ax + 118pt, 96pt), (ax + 37pt, 116pt))
      arrow((ax + 130pt, 96pt), (ax + 121pt, 116pt))
      arrow((ax + 142pt, 96pt), (ax + 204pt, 116pt))
      node(ax + 2pt, 160pt, 70pt, 16pt, mono[src/widgets.py], fill: app-fill)
      arrow((ax + 37pt, 132pt), (ax + 37pt, 160pt))
      // Acciones de la barra inferior
      node(ax + 170pt, 160pt, 68pt, 16pt, [Limpiar código], size: 6.8pt)
      node(ax + 170pt, 182pt, 68pt, 16pt, [Pantalla completa], size: 6.8pt)
      node(ax + 170pt, 204pt, 68pt, 16pt, [Cerrar aplicación], size: 6.8pt)
      arrow((ax + 204pt, 132pt), (ax + 204pt, 160pt))
      label-at(ax + 2pt, 188pt, [Cada componente envía su código fuente al panel de código.], w: 150pt, alignment: left, size: 6.5pt, fill: c-mute)

      // --- Grupo Widgets --------------------------------------------
      place(top + left, dx: 0pt, dy: 48pt, rect(width: 259pt, height: 136pt, stroke: (paint: c-orange, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(4pt, 49pt, [Widgets], w: 60pt, alignment: left, size: 7pt, fill: c-orange, weight: "bold")
      let wn = ([Animaciones y controles visuales], [Girasol], [Cronómetro], [Reproducción de audio], [Paleta de colores], [Fecha y hora], [Entrada al cubo Rubik])
      let ww = 117pt
      for (i, t) in wn.enumerate() {
        let col = calc.rem(i, 2)
        let row = calc.quo(i, 2)
        node(8pt + col * (ww + 9pt), 62pt + row * 30pt, ww, 22pt, t, fill: wid-fill, size: 6.8pt)
      }
      arrow((ax + 2pt, 168pt), (259pt, 168pt), stroke: (paint: c-mute, thickness: 0.6pt, dash: "dotted"), color: c-mute)

      // --- Subsistema Rubik -----------------------------------------
      let ry = 206pt
      place(top + left, dx: 0pt, dy: ry, rect(width: 259pt, height: 130pt, stroke: (paint: c-mute, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(4pt, ry + 1pt, [Cubo Rubik], w: 70pt, alignment: left, size: 7pt, fill: c-mute, weight: "bold")
      node(56pt, ry + 14pt, 140pt, 16pt, [Interfaz Rubik], fill: rub-fill, size: 7pt, bold: true)
      let cy = ry + 52pt
      node(6pt, cy, 64pt, 24pt, mono[RubikCubeState], fill: rub-fill)
      node(76pt, cy, 52pt, 24pt, [Kociemba], fill: rub-fill, size: 6.8pt)
      node(134pt, cy, 58pt, 24pt, [Captura de cámara], fill: rub-fill, size: 6.8pt)
      node(198pt, cy, 56pt, 24pt, [Generación y reproducción de WAV], fill: rub-fill, size: 6pt)
      node(120pt, cy + 42pt, 34pt, 16pt, [OpenCV], fill: rub-fill, size: 6.5pt)
      node(172pt, cy + 42pt, 34pt, 16pt, [NumPy], fill: rub-fill, size: 6.5pt)
      for tx in (38pt, 102pt, 163pt, 226pt) {
        arrow((126pt, ry + 30pt), (tx, cy))
      }
      arrow((163pt, cy + 24pt), (137pt, cy + 42pt))
      arrow((163pt, cy + 24pt), (189pt, cy + 42pt))
      // Entrada Rubik -> Interfaz Rubik
      arrow((8pt + 58pt, 62pt + 3 * 30pt + 22pt), (66pt, ry + 14pt))
    })
  },
  caption: [Arquitectura de la aplicación: módulos, _widgets_ y subsistema del cubo Rubik.],
) <fig:arch>

// =====================================================================
= Análisis de los componentes

El conjunto de componentes está dominado por animaciones simples de ícono (@fig:dist): nueve de los quince componentes (60 %) generan únicamente una animación que afecta su ícono, mientras que las tres mini-aplicaciones (20 %) son la animación de _sunflower_, el cronómetro y el solucionador de cubo Rubik. El audio, la paleta de fondo y el reloj cuentan con un componente cada uno.

#figure(
  hbar(
    (
      ([Animación de ícono], 9),
      ([Mini-aplicación], 3),
      ([Audio], 1),
      ([Paleta de fondo], 1),
      ([Reloj], 1),
    ),
    10, (0, 2, 4, 6, 8, 10),
    xlabel: [Número de componentes],
  ),
  caption: [Componentes según su comportamiento (15 en total).],
) <fig:dist>

== Organización del código fuente

La @tab:mod enumera los módulos de código fuente mencionados en la arquitectura y la responsabilidad de cada uno.

#figure(
  rule-table(
    (auto, 1fr),
    th[Módulo], th[Responsabilidad],
    table.hline(stroke: 0.5pt),
    [`src/main.py`], [Punto de entrada; construye el panel izquierdo, el panel de código y la barra inferior],
    [`src/widgets.py`], [Componentes: animaciones, girasol, cronómetro, audio, paleta, reloj y entrada al cubo Rubik],
    [`src/layout.py`], [`ScreenMetrics`, `GridLayout`, `PALETTES`, `Palette`],
    [`src/shimmer.py`], [_Shimmer_ de inicio y cierre],
  ),
  caption: [Módulos de código fuente y sus responsabilidades],
  kind: table,
) <tab:mod>

// =====================================================================
= Roadmap

El trabajo previsto para noviembre–diciembre de 2026 comprende tres elementos, resumidos en la @tab:road y cuantificados en la @fig:road: el ajuste estético de la interfaz en los sistemas operativos objetivo, el arreglo de _bugs_ o mejora en las animaciones de componentes, y el empaquetado de la aplicación. Ninguna de las tareas está marcada como completada.

#figure(
  rule-table(
    (1fr, auto),
    th[Tarea], th[Estado],
    table.hline(stroke: 0.5pt),
    [Ajuste estético de la interfaz en los SSOO objetivos], [Pendiente],
    [Arreglo de _bugs_ o mejora en las animaciones de componentes], [Pendiente],
    [Empaquetado: archivo `.exe` para Windows], [Pendiente],
    [Empaquetado: archivo `.app` o `.pkg` para macOS], [Pendiente],
    [Empaquetado: archivo `.rpm` o `.AppImage` para Linux], [Pendiente],
  ),
  caption: [Roadmap, noviembre–diciembre de 2026],
  kind: table,
) <tab:road>

#figure(
  {
    let data = (
      ([Ajuste estético], 1),
      ([_Bugs_ / animaciones], 1),
      ([Empaquetado], 3),
    )
    hbar(data, 4, (0, 1, 2, 3, 4), color: c-orange, xlabel: [Tareas pendientes (completadas: 0)])
  },
  caption: [Tareas pendientes del _roadmap_ por elemento de trabajo.],
) <fig:road>

// =====================================================================
= Conclusiones

El proyecto ofrece una aplicación de escritorio multiplataforma que combina quince pequeños componentes interactivos con la visualización de su propio código fuente. Su arquitectura basada en Flet separa el punto de entrada, las métricas de diseño y paletas, el conjunto de _widgets_ y el subsistema del cubo Rubik. El trabajo pendiente se concentra en el ajuste estético en cada sistema operativo objetivo, el arreglo de _bugs_ y el empaquetado para Windows, macOS y Linux.

== Licencia

El código se publica bajo licencia MIT. Consúltese el documento `LICENSE` del repositorio.

== Proyecto

El acceso al proyecto es mediante el repositorio de GitHub. Consúltese el hipervínculo https://github.com/rosendocamal/advanced-programming-topics.

// =====================================================================
#set par(first-line-indent: 0pt)
#show bibliography: set text(size: 8pt)
#bibliography(
  bytes("flet:
  type: Web
  title: \"Flet: build multi-platform apps in Python\"
  url: https://flet.dev
kociemba:
  type: Web
  title: \"Two-Phase Algorithm\"
  author: Kociemba, Herbert
  url: https://kociemba.org/cube.htm
opencv:
  type: Article
  title: \"The OpenCV Library\"
  author: Bradski, G.
  date: 2000
  parent:
    type: Periodical
    title: \"Dr. Dobb's Journal of Software Tools\"
numpy:
  type: Article
  title: \"Array programming with NumPy\"
  author:
    - Harris, Charles R.
    - Millman, K. Jarrod
    - van der Walt, Stéfan J.
    - Gommers, Ralf
  date: 2020-09
  parent:
    type: Periodical
    title: Nature
    volume: 585
    issue: 7825
  page-range: 357-362
  doi: 10.1038/s41586-020-2649-2
uv:
  type: Web
  title: \"uv: an extremely fast Python package and project manager\"
  author: Astral Software Inc.
  url: https://docs.astral.sh/uv/
"),
  title: [Referencias],
  style: "ieee",
)
