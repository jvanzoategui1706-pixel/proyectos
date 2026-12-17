// ===================================================
//  NEXORA - Lógica de la página (JavaScript puro)
// ===================================================

// 1. MATERIAS: cada una con su color
const categorias = [
  { nombre: "Matemáticas", color: "#2563eb" },
  { nombre: "Lenguaje",    color: "#db2777" },
  { nombre: "Inglés",      color: "#16a34a" },
  { nombre: "Ciencias",    color: "#ea580c" },
  { nombre: "Física",      color: "#7c3aed" },
  { nombre: "Química",     color: "#0891b2" }
];

// 2. PROFESORES DE EJEMPLO (datos ficticios)
const clasesEjemplo = [
  { id: 1, nombre: "María Fernández", materia: "Matemáticas", zona: "La Luján",         nivel: "Primaria y Secundaria", precio: 30, whatsapp: "70000001" },
  { id: 2, nombre: "Carlos Rojas",    materia: "Física",      zona: "Plan 3000",        nivel: "Secundaria",            precio: 40, whatsapp: "70000002" },
  { id: 3, nombre: "Ana Gutiérrez",   materia: "Inglés",      zona: "Distrito 8",       nivel: "Primaria y Secundaria", precio: 35, whatsapp: "70000003" },
  { id: 4, nombre: "Luis Mamani",     materia: "Química",     zona: "Pampa de la Isla", nivel: "Secundaria",            precio: 40, whatsapp: "70000004" },
  { id: 5, nombre: "Rosa Vargas",     materia: "Lenguaje",    zona: "La Luján",         nivel: "Primaria",              precio: 25, whatsapp: "70000005" },
  { id: 6, nombre: "Jorge Suárez",    materia: "Ciencias",    zona: "Plan 3000",        nivel: "Primaria",              precio: 25, whatsapp: "70000006" }
];

// 3. GUARDAR Y LEER DEL NAVEGADOR (localStorage)
//    Así las clases nuevas y los clics no se pierden al recargar.
function leer(clave, valorPorDefecto) {
  try {
    const dato = localStorage.getItem(clave);
    return dato ? JSON.parse(dato) : valorPorDefecto;
  } catch (error) {
    return valorPorDefecto;
  }
}

function guardar(clave, valor) {
  try {
    localStorage.setItem(clave, JSON.stringify(valor));
  } catch (error) {
    // Si el navegador no permite guardar, la página sigue funcionando
  }
}

let clases = leer("nexora_clases", clasesEjemplo);
let clics  = leer("nexora_clics", {});   // { idClase: cantidad }

// 4. ESTADO DE LOS FILTROS
let materiaActiva = "Todas";

// 5. ELEMENTOS DEL HTML
const contCategorias = document.getElementById("categorias");
const listaClases    = document.getElementById("listaClases");
const sinResultados  = document.getElementById("sinResultados");
const buscador       = document.getElementById("buscador");
const selectZona     = document.getElementById("zona");
const selectMateria  = document.getElementById("materia");
const formClase      = document.getElementById("formClase");
const mensaje        = document.getElementById("mensaje");

// Devuelve el color de una materia
function colorDe(materia) {
  const cat = categorias.find(c => c.nombre === materia);
  return cat ? cat.color : "#6b7280";
}

// 6. DIBUJAR LOS BOTONES DE MATERIAS
function mostrarCategorias() {
  const todas = [{ nombre: "Todas", color: "#1f2937" }, ...categorias];
  contCategorias.innerHTML = "";

  todas.forEach(cat => {
    const boton = document.createElement("button");
    boton.textContent = cat.nombre;
    boton.className = "categoria" + (cat.nombre === materiaActiva ? " activa" : "");
    boton.style.setProperty("--color", cat.color);

    boton.addEventListener("click", () => {
      materiaActiva = cat.nombre;
      mostrarCategorias();
      mostrarClases();
    });

    contCategorias.appendChild(boton);
  });
}

// 7. LLENAR EL SELECT DE MATERIAS DEL FORMULARIO
function llenarSelectMaterias() {
  categorias.forEach(cat => {
    const opcion = document.createElement("option");
    opcion.value = cat.nombre;
    opcion.textContent = cat.nombre;
    selectMateria.appendChild(opcion);
  });
}

// 8. DIBUJAR LAS TARJETAS (aplicando búsqueda + materia + zona)
function mostrarClases() {
  const texto = buscador.value.toLowerCase();
  const zona  = selectZona.value;

  const filtradas = clases.filter(c => {
    const coincideTexto   = c.nombre.toLowerCase().includes(texto) || c.materia.toLowerCase().includes(texto);
    const coincideMateria = materiaActiva === "Todas" || c.materia === materiaActiva;
    const coincideZona    = zona === "Todas" || c.zona === zona;
    return coincideTexto && coincideMateria && coincideZona;
  });

  listaClases.innerHTML = "";
  sinResultados.style.display = filtradas.length === 0 ? "block" : "none";

  filtradas.forEach(c => {
    const tarjeta = document.createElement("div");
    tarjeta.className = "tarjeta";
    tarjeta.style.setProperty("--color", colorDe(c.materia));

    const mensajeWsp = encodeURIComponent("Hola " + c.nombre + ", vi tu clase de " + c.materia + " en Nexora y quiero más información.");
    const enlace = "https://wa.me/591" + c.whatsapp + "?text=" + mensajeWsp;
    const totalClics = clics[c.id] || 0;

    tarjeta.innerHTML = `
      <span class="etiqueta"></span>
      <h3></h3>
      <p class="dato">📍 <span class="t-zona"></span></p>
      <p class="dato">🎓 <span class="t-nivel"></span></p>
      <p class="precio"></p>
      <a class="btn-whatsapp" href="${enlace}" target="_blank" rel="noopener">Contactar por WhatsApp</a>
      <p class="contador">${totalClics} contacto(s)</p>
    `;

    // Usamos textContent para que el texto escrito en el formulario no se lea como HTML
    tarjeta.querySelector(".etiqueta").textContent = c.materia;
    tarjeta.querySelector("h3").textContent        = c.nombre;
    tarjeta.querySelector(".t-zona").textContent   = c.zona;
    tarjeta.querySelector(".t-nivel").textContent  = c.nivel;
    tarjeta.querySelector(".precio").textContent   = c.precio + " Bs / hora";

    // Contador de clics de WhatsApp
    tarjeta.querySelector(".btn-whatsapp").addEventListener("click", () => {
      clics[c.id] = (clics[c.id] || 0) + 1;
      guardar("nexora_clics", clics);
      tarjeta.querySelector(".contador").textContent = clics[c.id] + " contacto(s)";
    });

    listaClases.appendChild(tarjeta);
  });
}

// 9. FORMULARIO: agregar una nueva clase
formClase.addEventListener("submit", evento => {
  evento.preventDefault();   // evita que la página se recargue

  const nueva = {
    id: Date.now(),          // id único usando la hora actual
    nombre:   document.getElementById("nombre").value.trim(),
    materia:  selectMateria.value,
    zona:     document.getElementById("zonaForm").value,
    nivel:    document.getElementById("nivel").value,
    precio:   Number(document.getElementById("precio").value),
    whatsapp: document.getElementById("whatsapp").value.trim()
  };

  clases.push(nueva);
  guardar("nexora_clases", clases);

  formClase.reset();
  mensaje.textContent = "¡Tu clase fue publicada!";
  setTimeout(() => (mensaje.textContent = ""), 3000);

  // Volvemos a mostrar todo para que aparezca la nueva clase
  materiaActiva = "Todas";
  selectZona.value = "Todas";
  buscador.value = "";
  mostrarCategorias();
  mostrarClases();
});

// 10. EVENTOS DE LOS FILTROS
buscador.addEventListener("input", mostrarClases);
selectZona.addEventListener("change", mostrarClases);

// 11. MENÚ EN CELULAR
const btnMenu = document.getElementById("btnMenu");
const menu    = document.getElementById("menu");

btnMenu.addEventListener("click", () => menu.classList.toggle("abierto"));
menu.querySelectorAll("a").forEach(a =>
  a.addEventListener("click", () => menu.classList.remove("abierto"))
);

// 12. INICIO
mostrarCategorias();
llenarSelectMaterias();
mostrarClases();
