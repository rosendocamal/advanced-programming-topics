// =====================================================================
//  IEEE-format technical report — compile with:  typst compile paper.typ
//  Fonts: Times New Roman (falls back to Liberation Serif / Libertinus Serif)
//  No external packages are required; every chart and diagram is drawn
//  natively in Typst.
// =====================================================================

// ---------------------------------------------------------------------
//  INSTITUTIONAL DATA — fill in any field below; empty fields are omitted
//  automatically from the author block and from Table I.
// ---------------------------------------------------------------------
#let uni = (
  university: "",
  faculty: "",
  department: "",
  program: "",
  course: "Tópicos Avanzados de Programación",
  instructor: "",
  city: "",
  country: "",
)

#let members = (
  (name: "Fernando Trejo", github: "Fernatego", id: "", email: ""),
  (name: "Luis Jiménez", github: "luis2406perez-pixel", id: "", email: ""),
  (name: "Manuel Cima", github: "ManuelCima889", id: "", email: ""),
  (name: "Rosendo Camal", github: "rosendocamal", id: "", email: ""),
)

#let paper-title = [Cross-Platform Desktop Application of Interactive Widgets with Live Source Code Display]

// ---------------------------------------------------------------------
//  Palette (categorical slots 1–2, validated reference palette)
// ---------------------------------------------------------------------
#let c-blue = rgb("#257de0")
#let c-orange = rgb("#f47230")
#let c-ink = rgb("#191919")
#let c-mute = rgb("#666666")
#let c-grid = rgb("#d9d9d9")

// ---------------------------------------------------------------------
//  Page, text and paragraph (IEEE conference layout)
// ---------------------------------------------------------------------
#set document(title: "Advanced Programming Topics Project", author: members.map(m => m.name))
#set page(
  paper: "us-letter",
  margin: (x: 0.625in, top: 0.75in, bottom: 1in),
  columns: 2,
  numbering: none,
)
#set columns(gutter: 0.25in)
#set text(font: ("Times New Roman", "Liberation Serif", "Libertinus Serif"), size: 10pt, lang: "en")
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

// Figures and tables
#set figure(supplement: [Fig.], gap: 0.6em)
#show figure.where(kind: table): set figure(supplement: [Table], numbering: "I")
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
//  Native drawing helpers
// ---------------------------------------------------------------------

// Arrow head drawn as a small polygon at `to`, pointing away from `from`.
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

// Horizontal bar chart: data = ((label, value), ...)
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
//  TITLE BLOCK (spans both columns)
// =====================================================================
#let aff-lines = (uni.department, uni.faculty, uni.university, ..if uni.city != "" or uni.country != "" { (
  (uni.city, uni.country).filter(x => x != "").join(", "),) } else { () }).filter(x => x != "")

#place(top + center, float: true, scope: "parent", clearance: 1.6em)[
  #set par(first-line-indent: 0pt, justify: false, leading: 0.5em)
  #align(center)[
    #text(size: 24pt)[#paper-title]
    #v(1.1em)
    #grid(
      columns: (1fr,) * members.len(),
      column-gutter: 6pt,
      ..members.map(m => align(center, text(size: 9.5pt)[
        #text(size: 11pt)[#m.name] \
        #for l in aff-lines [#emph(l) \ ]
        #if m.id != "" [ID: #m.id \ ]
        #if m.email != "" [#m.email \ ]
        #link("https://github.com/" + m.github)[github.com/#m.github]
      ])),
    )
  ]
]

// =====================================================================
//  ABSTRACT & INDEX TERMS
// =====================================================================
#{
  set text(size: 9pt, weight: "bold")
  set par(first-line-indent: 1em, leading: 0.5em)
  [_Abstract_—This report documents a cross-platform desktop application organized in two main panels. The left panel hosts fifteen small components with basic functionality; activating any of them shows its source code in the right panel. Nine components only animate their own icon, three are mini-applications (a sunflower animation, a stopwatch and a Rubik's cube solver), one plays a song, one changes the tonalities of the main window background, and one displays the current date and time. A bottom bar provides actions to clear the code panel, toggle full screen and exit. The application is implemented in Python with the Flet framework, uses Kociemba's algorithm, OpenCV and NumPy for the cube solver, and is managed with `uv`. The report describes the project capabilities, application flow, technology stack, architecture and development roadmap.]
  v(0.6em)
  [_Index Terms_—cross-platform desktop application, Flet, Python, graphical user interface, Rubik's cube solver, computer vision, source code visualization.]
}

// =====================================================================
= Introduction

The project is a desktop application for Windows, macOS and Linux built around two main panels (columns). The first panel contains small components with basic functionalities; pressing one of them makes the second panel display the source code of that component. In this way the application doubles as a running demonstration and as a browsable source reference.

This report is organized as follows. Section II presents the institutional and team information. Section III describes the capabilities of the project. Section IV covers requirements and installation. Section V details the application flow, Section VI lists the technologies, and Section VII describes the architecture. Section VIII analyzes the component set, Section IX presents the roadmap, and Section X concludes.

// =====================================================================
= Institutional and Team Information

@tab:inst summarizes the academic context of the project and @tab:team lists the development team. Both tables are generated from the data block at the top of this source file; fields left empty there are omitted.

#let inst-rows = (
  ("University", uni.university),
  ("Faculty", uni.faculty),
  ("Department", uni.department),
  ("Academic program", uni.program),
  ("Course", uni.course),
  ("Instructor", uni.instructor),
  ("City", uni.city),
  ("Country", uni.country),
  ("Project", [Advanced Programming Topics Project]),
  ("Repository license", [MIT]),
).filter(r => r.at(1) != "")

#figure(
  rule-table(
    (auto, 1fr),
    th[Field], th[Value],
    table.hline(stroke: 0.5pt),
    ..inst-rows.map(r => (r.at(0), r.at(1))).flatten(),
  ),
  caption: [Institutional data],
  kind: table,
) <tab:inst>

#let show-id = members.any(m => m.id != "")
#let show-mail = members.any(m => m.email != "")
#figure(
  rule-table(
    (auto, 1fr, ..if show-id { (auto,) } else { () }, ..if show-mail { (auto,) } else { () }),
    th[Name], th[GitHub],
    ..if show-id { (th[ID],) } else { () },
    ..if show-mail { (th[E-mail],) } else { () },
    table.hline(stroke: 0.5pt),
    ..members.map(m => (
      m.name,
      raw(m.github),
      ..if show-id { (m.id,) } else { () },
      ..if show-mail { (m.email,) } else { () },
    )).flatten(),
  ),
  caption: [Development team],
  kind: table,
) <tab:team>

// =====================================================================
= Project Capabilities

The application has two main functions: displaying components in the left panel and displaying their source code in the right panel. Each component consists of an icon with a button beneath it; the button triggers either an animation or a mini-application. The source code panel shows the code with which each component was built, and this happens only when the user interacts with the corresponding component. A horizontal bar at the bottom contains buttons to clear the code panel, minimize or toggle full screen, and exit the application.

@fig:main shows the main screen at launch, @fig:rubik shows the Rubik's cube solver component, and @fig:code shows the right panel with printed source code.

#figure(
  image("../.github/assets/main-screen.png", width: 100%),
  caption: [Main screen at application launch.],
) <fig:main>

#figure(
  image("../.github/assets/rubik-widget.png", width: 100%),
  caption: [Rubik's cube solver component.],
) <fig:rubik>

#figure(
  image("../.github/assets/code-column-screen.png", width: 100%),
  caption: [Right panel with the source code printed.],
) <fig:code>

== Component Set

There are fifteen components in total. @tab:comp classifies them by behavior.

#figure(
  rule-table(
    (1fr, auto, 1.6fr),
    th[Behavior], th[Count], th[Description],
    table.hline(stroke: 0.5pt),
    [Icon animation], [9], [Animation that affects only the component icon],
    [Mini-application], [3], [Sunflower animation, stopwatch, Rubik's cube solver],
    [Audio], [1], [Activates a song],
    [Background palette], [1], [Changes the background tonalities of the main application],
    [Clock], [1], [Shows the current date and time],
    table.hline(stroke: 0.5pt),
    [*Total*], [*15*], [],
  ),
  caption: [Classification of the application components],
  kind: table,
) <tab:comp>

// =====================================================================
= Requirements and Installation

The application will be packaged for each of the target operating systems, and the particularities of installing each binary or installable file will be documented. The detailed requirements and installation instructions are therefore tied to the packaging milestone of the roadmap (Section IX).

#figure(
  rule-table(
    (auto, 1fr),
    th[Platform], th[Planned package],
    table.hline(stroke: 0.5pt),
    [Windows], [`.exe`],
    [macOS], [`.app` or `.pkg`],
    [Linux], [`.rpm` or `.AppImage`],
  ),
  caption: [Planned distributable packages per target platform],
  kind: table,
) <tab:pkg>

// =====================================================================
= Application Flow

@fig:seq depicts the interaction between the user and the application. The user selects a component in the grid; pressing its button runs the associated event. The component updates its animation or opens a dialog and sends a source code reader to the code panel, which then shows the code to the user. Independently, the bottom bar offers three actions: clear (the code panel restores its initial message), full screen (toggles full-screen mode in the Flet UI), and exit (destroys the window).

#figure(
  scope: "parent",
  placement: top,
  {
    let W = 7.1 * 72pt
    let H = 312pt
    let names = ([User], [Flet UI], [Component grid], [Components], [Code panel], [Bottom bar])
    let n = names.len()
    let step = W / n
    let xs = range(n).map(i => step * (i + 0.5))
    box(width: W, height: H, {
      // Lifelines and headers
      for i in range(n) {
        let x = xs.at(i)
        node(x - 40pt, 0pt, 80pt, 16pt, names.at(i), fill: rgb("#eef3fb"), size: 7.5pt, bold: true)
        place(top + left, line(start: (x, 16pt), end: (x, H), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      }
      // Messages: (from, to, y, text)
      let msg(a, b, y, t, dashed: false) = {
        let s = if dashed { (paint: c-ink, thickness: 0.6pt, dash: "dashed") } else { 0.6pt + c-ink }
        arrow((xs.at(a), y), (xs.at(b) + if b > a { -2pt } else { 2pt }, y), stroke: s)
        let mid = (xs.at(a) + xs.at(b)) / 2
        label-at(mid, y - 9pt, t, w: calc.abs(xs.at(b) - xs.at(a)) + 30pt, size: 6.8pt)
      }
      msg(0, 2, 38pt, "1. selects a component")
      msg(2, 3, 56pt, "2. runs event on button press")
      // self message on Components
      let sx = xs.at(3)
      seg((sx, 76pt), (sx + 26pt, 76pt))
      seg((sx + 26pt, 76pt), (sx + 26pt, 90pt))
      arrow((sx + 26pt, 90pt), (sx + 2pt, 90pt))
      label-at(sx + 30pt, 77pt, "3. updates animation / opens dialog", w: 120pt, alignment: left, size: 6.8pt)
      msg(3, 4, 112pt, "4. sends source code reader")
      msg(4, 0, 130pt, "5. shows source code", dashed: true)

      // alt frame
      let fy = 146pt
      let fh = H - fy - 4pt
      place(top + left, dx: 4pt, dy: fy, rect(width: W - 8pt, height: fh, stroke: 0.6pt + c-mute, fill: none))
      place(top + left, dx: 4pt, dy: fy, rect(width: 20pt, height: 11pt, fill: rgb("#eef3fb"), stroke: 0.6pt + c-mute,
        align(center + horizon, text(size: 6.5pt, weight: "bold")[alt])))
      let sec(y, tag) = label-at(32pt, y, tag, w: 60pt, alignment: left, size: 6.8pt, fill: c-mute)
      sec(fy + 4pt, [\[clear\]])
      msg(0, 5, fy + 26pt, "6. presses clear")
      msg(5, 4, fy + 42pt, "7. restores initial message")
      let y2 = fy + 52pt
      place(top + left, dx: 4pt, dy: y2, line(start: (0pt, 0pt), end: (W - 8pt, 0pt), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      sec(y2 + 4pt, [\[full screen\]])
      msg(0, 5, y2 + 26pt, "8. presses full screen")
      msg(5, 1, y2 + 42pt, "9. toggles full screen")
      let y3 = y2 + 52pt
      place(top + left, dx: 4pt, dy: y3, line(start: (0pt, 0pt), end: (W - 8pt, 0pt), stroke: (paint: c-mute, thickness: 0.5pt, dash: "dashed")))
      sec(y3 + 4pt, [\[exit\]])
      msg(0, 5, y3 + 26pt, "10. presses exit")
      msg(5, 1, y3 + 42pt, "11. destroys the window")
    })
  },
  caption: [Sequence diagram of the application flow: component interaction and bottom-bar actions.],
) <fig:seq>

// =====================================================================
= Technologies

The technology stack and the development and target environments are listed in @tab:tech.

#figure(
  rule-table(
    (auto, 1fr, auto),
    th[Category], th[Technology], th[Version],
    table.hline(stroke: 0.5pt),
    [Language], [Python], [3.14+],
    [Framework], [`flet`], [≥ 1.1.2],
    [Framework], [`kociemba`], [≥ 1.2.1],
    [Framework], [`numpy`], [≥ 2.2.6],
    [Framework], [`opencv-python`], [≥ 5.0.0.93],
    [Framework], [`opencv-python-headless`], [≥ 5.0.0.93],
    [Tooling], [`uv` (package and project manager)], [—],
    [Tooling], [Git, GitHub (website and `gh`)], [—],
    [Environment], [Windows, macOS, Linux], [—],
  ),
  caption: [Technologies used],
  kind: table,
) <tab:tech>

Flet provides the graphical interface #cite(<flet>), the `kociemba` package supplies the Rubik's cube solving algorithm #cite(<kociemba>), and OpenCV #cite(<opencv>) together with NumPy #cite(<numpy>) support the camera capture used by the cube solver. Dependency and environment management relies on `uv` #cite(<uv>).

// =====================================================================
= Architecture and Design Decisions

@fig:arch shows the architecture. The user interacts with the Flet UI, which loads the entry point `src/main.py`. The entry point builds three areas: the left panel, the source code panel, and the bottom bar. The left panel is populated from `src/widgets.py`; `src/layout.py` provides `ScreenMetrics` and `GridLayout` as well as the `PALETTES` and `Palette` definitions; and `src/shimmer.py` implements the shimmer effect shown at startup and shutdown.

The widget module groups animations and visual controls, the sunflower, the stopwatch, audio playback, the color palette, the date and time clock, and the entry to the Rubik's cube solver. The latter opens its own interface, which holds the cube state (`RubikCubeState`), calls Kociemba's solver, captures images through the camera using OpenCV and NumPy, and generates and plays WAV sounds. Every widget, including the Rubik entry, sends its source code to the right panel, whereas the bottom bar exposes the actions clear code, full screen and close application.

#figure(
  scope: "parent",
  placement: top,
  {
    let W = 7.1 * 72pt
    let H = 338pt
    let app-fill = rgb("#eef3fb")
    let wid-fill = rgb("#fdf0e8")
    let rub-fill = rgb("#f2f2f2")
    let ax = 271pt   // left edge of the Application group
    let mono(t) = text(font: ("DejaVu Sans Mono", "Liberation Mono"), size: 6.4pt, t)
    box(width: W, height: H, {
      // --- Application group ---------------------------------------
      place(top + left, dx: ax, dy: 48pt, rect(width: 240pt, height: 174pt, stroke: (paint: c-blue, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(ax + 4pt, 49pt, [Application], w: 60pt, alignment: left, size: 7pt, fill: c-blue, weight: "bold")
      node(ax + 95pt, 0pt, 50pt, 16pt, [User], size: 7.5pt)
      node(ax + 95pt, 26pt, 50pt, 16pt, [Flet UI], fill: app-fill, size: 7.5pt)
      arrow((ax + 120pt, 16pt), (ax + 120pt, 26pt))
      node(ax + 98pt, 62pt, 64pt, 34pt, mono[src/main.py], fill: app-fill)
      arrow((ax + 120pt, 42pt), (ax + 130pt, 62pt))
      node(ax + 2pt, 62pt, 80pt, 34pt, [#mono[src/layout.py] \ ScreenMetrics, GridLayout, \ PALETTES, Palette], fill: app-fill, size: 6pt)
      node(ax + 178pt, 62pt, 60pt, 34pt, [#mono[src/shimmer.py] \ startup and close \ shimmer], fill: app-fill, size: 6pt)
      arrow((ax + 98pt, 79pt), (ax + 82pt, 79pt))
      arrow((ax + 162pt, 79pt), (ax + 178pt, 79pt))
      node(ax + 2pt, 116pt, 70pt, 16pt, [Left panel], fill: app-fill)
      node(ax + 86pt, 116pt, 70pt, 16pt, [Code panel], fill: app-fill)
      node(ax + 170pt, 116pt, 68pt, 16pt, [Bottom bar], fill: app-fill)
      arrow((ax + 118pt, 96pt), (ax + 37pt, 116pt))
      arrow((ax + 130pt, 96pt), (ax + 121pt, 116pt))
      arrow((ax + 142pt, 96pt), (ax + 204pt, 116pt))
      node(ax + 2pt, 160pt, 70pt, 16pt, mono[src/widgets.py], fill: app-fill)
      arrow((ax + 37pt, 132pt), (ax + 37pt, 160pt))
      // Bottom bar actions
      node(ax + 170pt, 160pt, 68pt, 16pt, [Clear code], size: 6.8pt)
      node(ax + 170pt, 182pt, 68pt, 16pt, [Full screen], size: 6.8pt)
      node(ax + 170pt, 204pt, 68pt, 16pt, [Close application], size: 6.4pt)
      arrow((ax + 204pt, 132pt), (ax + 204pt, 160pt))
      label-at(ax + 2pt, 188pt, [Each widget sends its source code to the code panel.], w: 150pt, alignment: left, size: 6.5pt, fill: c-mute)

      // --- Widget set group ----------------------------------------
      place(top + left, dx: 0pt, dy: 48pt, rect(width: 259pt, height: 136pt, stroke: (paint: c-orange, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(4pt, 49pt, [Widget set], w: 60pt, alignment: left, size: 7pt, fill: c-orange, weight: "bold")
      let wn = ([Animations and visual controls], [Sunflower], [Stopwatch], [Audio playback], [Color palette], [Date and time], [Rubik's cube entry])
      let ww = 117pt
      for (i, t) in wn.enumerate() {
        let col = calc.rem(i, 2)
        let row = calc.quo(i, 2)
        node(8pt + col * (ww + 9pt), 62pt + row * 30pt, ww, 22pt, t, fill: wid-fill, size: 6.8pt)
      }
      arrow((ax + 2pt, 168pt), (259pt, 168pt), stroke: (paint: c-mute, thickness: 0.6pt, dash: "dotted"), color: c-mute)

      // --- Rubik subsystem -----------------------------------------
      let ry = 206pt
      place(top + left, dx: 0pt, dy: ry, rect(width: 259pt, height: 130pt, stroke: (paint: c-mute, thickness: 0.7pt, dash: "dashed"), radius: 3pt))
      label-at(4pt, ry + 1pt, [Rubik subsystem], w: 70pt, alignment: left, size: 7pt, fill: c-mute, weight: "bold")
      node(56pt, ry + 14pt, 140pt, 16pt, [Rubik interface], fill: rub-fill, size: 7pt, bold: true)
      let cy = ry + 52pt
      node(6pt, cy, 64pt, 24pt, mono[RubikCubeState], fill: rub-fill)
      node(76pt, cy, 52pt, 24pt, [Kociemba], fill: rub-fill, size: 6.8pt)
      node(134pt, cy, 58pt, 24pt, [Camera capture], fill: rub-fill, size: 6.8pt)
      node(198pt, cy, 56pt, 24pt, [WAV generation and playback], fill: rub-fill, size: 6pt)
      node(120pt, cy + 42pt, 34pt, 16pt, [OpenCV], fill: rub-fill, size: 6.5pt)
      node(172pt, cy + 42pt, 34pt, 16pt, [NumPy], fill: rub-fill, size: 6.5pt)
      for tx in (38pt, 102pt, 163pt, 226pt) {
        arrow((126pt, ry + 30pt), (tx, cy))
      }
      arrow((163pt, cy + 24pt), (137pt, cy + 42pt))
      arrow((163pt, cy + 24pt), (189pt, cy + 42pt))
      // Rubik entry -> Rubik interface
      arrow((8pt + 58pt, 62pt + 3 * 30pt + 22pt), (66pt, ry + 14pt))
    })
  },
  caption: [Architecture of the application: modules, widgets and the Rubik's cube subsystem.],
) <fig:arch>

// =====================================================================
= Component Analysis

The component set is dominated by simple icon animations (@fig:dist): nine of the fifteen components (60%) only animate their icon, while the three mini-applications (20%) concentrate the application logic, including the sunflower animation, the stopwatch and the Rubik's cube solver, the latter being the only one that involves computer vision and a solving algorithm. The audio, background-palette and clock components account for one component each.

#figure(
  hbar(
    (
      ([Icon animation], 9),
      ([Mini-application], 3),
      ([Audio], 1),
      ([Background palette], 1),
      ([Clock], 1),
    ),
    10, (0, 2, 4, 6, 8, 10),
    xlabel: [Number of components],
  ),
  caption: [Components by behavior (15 in total).],
) <fig:dist>

== Source Layout

@tab:mod lists the source modules named in the architecture and the responsibility attributed to each one.

#figure(
  rule-table(
    (auto, 1fr),
    th[Module], th[Responsibility],
    table.hline(stroke: 0.5pt),
    [`src/main.py`], [Entry point; builds left panel, code panel and bottom bar],
    [`src/widgets.py`], [Components: animations, sunflower, stopwatch, audio, palette, clock, Rubik entry],
    [`src/layout.py`], [`ScreenMetrics`, `GridLayout`, `PALETTES`, `Palette`],
    [`src/shimmer.py`], [Shimmer effect at startup and shutdown],
  ),
  caption: [Source modules and their responsibilities],
  kind: table,
) <tab:mod>

// =====================================================================
= Roadmap

The planned work for November–December 2026 comprises three items, summarized in @tab:road and quantified in @fig:road: aesthetic adjustment of the interface on the target operating systems, bug fixes or improvements to component animations, and application packaging for the three platforms. At the time of writing, none of the items is marked as completed.

#figure(
  rule-table(
    (1fr, auto),
    th[Task], th[Status],
    table.hline(stroke: 0.5pt),
    [Aesthetic adjustment of the interface on the target operating systems], [Pending],
    [Bug fixes or improvement of component animations], [Pending],
    [Packaging: `.exe` for Windows], [Pending],
    [Packaging: `.app` or `.pkg` for macOS], [Pending],
    [Packaging: `.rpm` or `.AppImage` for Linux], [Pending],
  ),
  caption: [Roadmap, November–December 2026],
  kind: table,
) <tab:road>

#figure(
  {
    let data = (
      ([Interface aesthetics], 1),
      ([Bugs / animations], 1),
      ([Packaging], 3),
    )
    hbar(data, 4, (0, 1, 2, 3, 4), color: c-orange, xlabel: [Pending tasks (completed: 0)])
  },
  caption: [Pending roadmap tasks by work item.],
) <fig:road>

// =====================================================================
= Conclusion

The project delivers a cross-platform desktop application that couples fifteen small interactive components with a live view of their own source code. Its Flet-based architecture separates the entry point, layout metrics and palettes, the widget set, and the Rubik's cube subsystem, which is the most elaborate component thanks to its solver and camera capture. The remaining effort is concentrated on aesthetic adjustment on each target platform, bug fixes, and packaging for Windows, macOS and Linux.

== Availability and License

The code is published under the MIT license; see the repository's `LICENSE` document.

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
  title: [References],
  style: "ieee",
)
