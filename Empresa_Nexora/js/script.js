/* =========================================================
   NEXORA - Funciones del sitio
   1. Menú hamburguesa (celular)
   2. Botón "volver arriba"
   3. Contador de cifras
   4. Animación al aparecer las tarjetas
   5. Validación del formulario de contacto
   6. Año actual en el pie de página
   ========================================================= */

/* ---------- 1. Menú hamburguesa ---------- */
const navBoton = document.getElementById("navBoton");
const navMenu = document.getElementById("navMenu");

navBoton.addEventListener("click", function () {
  navMenu.classList.toggle("abierto");
});

// Cierra el menú al tocar un enlace
document.querySelectorAll(".nav-menu a").forEach(function (enlace) {
  enlace.addEventListener("click", function () {
    navMenu.classList.remove("abierto");
  });
});

/* ---------- 2. Botón volver arriba ---------- */
const botonArriba = document.getElementById("arriba");

window.addEventListener("scroll", function () {
  if (window.scrollY > 400) {
    botonArriba.classList.add("mostrar");
  } else {
    botonArriba.classList.remove("mostrar");
  }
});

/* ---------- 3. Contador de cifras ---------- */
// Sube cada número desde 0 hasta el valor de data-numero
function animarNumero(elemento) {
  const final = Number(elemento.dataset.numero);
  let actual = 0;
  const paso = Math.ceil(final / 40);

  const intervalo = setInterval(function () {
    actual += paso;
    if (actual >= final) {
      actual = final;
      clearInterval(intervalo);
    }
    elemento.textContent = actual;
  }, 30);
}

/* ---------- 4. Animación al aparecer ---------- */
// Elementos que aparecen suavemente al bajar
const animados = document.querySelectorAll(".tarjeta, .ventaja, .paso");
animados.forEach(function (el) {
  el.classList.add("oculto");
});

// IntersectionObserver detecta cuándo un elemento entra en pantalla
const observador = new IntersectionObserver(function (entradas) {
  entradas.forEach(function (entrada) {
    if (entrada.isIntersecting) {
      const el = entrada.target;

      if (el.classList.contains("cifra-numero")) {
        animarNumero(el);
      } else {
        el.classList.add("visible");
      }
      observador.unobserve(el); // Solo se anima una vez
    }
  });
}, { threshold: 0.2 });

animados.forEach(function (el) { observador.observe(el); });
document.querySelectorAll(".cifra-numero").forEach(function (el) {
  observador.observe(el);
});

/* ---------- 5. Validación del formulario ---------- */
const formulario = document.getElementById("formulario");
const formMensaje = document.getElementById("formMensaje");

formulario.addEventListener("submit", function (evento) {
  evento.preventDefault(); // Evita que la página se recargue

  const nombre = document.getElementById("nombre");
  const correo = document.getElementById("correo");
  const servicio = document.getElementById("servicio");
  const mensaje = document.getElementById("mensaje");

  const campos = [nombre, correo, servicio, mensaje];
  let hayError = false;

  // Revisa que ningún campo esté vacío
  campos.forEach(function (campo) {
    if (campo.value.trim() === "") {
      campo.classList.add("error");
      hayError = true;
    } else {
      campo.classList.remove("error");
    }
  });

  // Revisa que el correo tenga formato válido
  const formatoCorreo = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  if (correo.value.trim() !== "" && !formatoCorreo.test(correo.value)) {
    correo.classList.add("error");
    mostrarMensaje("Escribe un correo válido.", "mal");
    return;
  }

  if (hayError) {
    mostrarMensaje("Completa todos los campos.", "mal");
    return;
  }

  // Todo correcto
  mostrarMensaje("¡Gracias, " + nombre.value.trim() + "! Te contactaremos pronto.", "bien");
  formulario.reset();
});

function mostrarMensaje(texto, tipo) {
  formMensaje.textContent = texto;
  formMensaje.className = "form-mensaje " + tipo;
}

/* ---------- 6. Año actual ---------- */
document.getElementById("anio").textContent = new Date().getFullYear();
