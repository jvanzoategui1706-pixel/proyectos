// =====================================================================
// NEXORA - Modo claro / oscuro
// Bootstrap 5.3 cambia todos sus colores con el atributo data-bs-theme
// en la etiqueta <html>. Aquí solo lo alternamos y lo guardamos.
// =====================================================================

const html = document.documentElement;
const botonTema = document.getElementById('boton-tema');
const iconoTema = document.getElementById('icono-tema');

function aplicarTema(tema) {
    html.setAttribute('data-bs-theme', tema);
    // Luna en modo claro, sol en modo oscuro
    iconoTema.className = tema === 'dark' ? 'bi bi-sun' : 'bi bi-moon';
}

// Al cargar: usar el tema guardado (o claro por defecto)
aplicarTema(localStorage.getItem('tema') || 'light');

// Al hacer clic: cambiar y guardar
botonTema.addEventListener('click', function () {
    const nuevoTema = html.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
    aplicarTema(nuevoTema);
    localStorage.setItem('tema', nuevoTema);
});
