function validarInput(input) {
    const valor = parseInt(input.value);

    // Verificamos si está vacío o es menor/igual a 0
    if (input.value.trim() === "" || isNaN(valor) || valor <= 0) {
        input.classList.add("is-invalid"); // Clase estándar de Bootstrap para error (borde rojo)
        input.classList.remove("is-valid");
    } else {
        input.classList.add("is-valid");   // Clase estándar de Bootstrap para éxito (borde verde)
        input.classList.remove("is-invalid");
    }
}