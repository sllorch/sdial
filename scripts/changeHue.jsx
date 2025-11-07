// Script para modificar el HUE del color foreground
// El valor de incremento se define directamente en el script

var increment = 5; // Este valor será reemplazado por Python

try {
    // Verificar que hay un documento abierto
    if (app.documents.length == 0) {
        // No hacer nada si no hay documento abierto
        // alert("No hay documento abierto");
    } else {
        // Obtener el color actual
        var currentColor = app.foregroundColor;
        var hsb = currentColor.hsb;
        
        // Calcular nuevo valor de HUE (0-360 grados)
        var newHue = hsb.hue + increment;
        
        // Wrap around para mantener en rango 0-360
        while (newHue > 360) newHue = newHue - 360;
        while (newHue < 0) newHue = 360 + newHue;
        
        // Crear nuevo color con el HUE modificado
        var newColor = new SolidColor();
        newColor.hsb.hue = newHue;
        newColor.hsb.saturation = hsb.saturation;
        newColor.hsb.brightness = hsb.brightness;
        
        // Aplicar el nuevo color
        app.foregroundColor = newColor;
    }
} catch(e) {
    // Error silencioso para no interrumpir el flujo
    // alert("Error modificando HUE: " + e.message);
}
