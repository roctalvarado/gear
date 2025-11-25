// Función para agregar una nueva fila a la tabla
function agregarFila() {
    const tbody = document.getElementById("tbody-engranes");
    const fila = document.createElement("tr");

    // Insertamos el HTML de la fila. 
    // Nota: Como 'validarInput' y 'eliminarFila' serán globales, funcionarán aquí también.
    fila.innerHTML = `
        <td><input type="number" name="diente[]" class="form-control" min="1" required oninput="validarInput(this)"></td>
        <td><input type="number" name="mant[]" class="form-control" min="1" required oninput="validarInput(this)"></td>
        <td><button type="button" class="btn btn-danger" onclick="eliminarFila(this)">Eliminar</button></td>
    `;
    tbody.appendChild(fila);
}

// Función para eliminar la fila seleccionada
function eliminarFila(btn) {
    // btn -> td -> tr -> remove()
    btn.parentElement.parentElement.remove();
}