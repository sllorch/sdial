// Script para modificar el BRILLO del color foreground
// El valor de incremento se define directamente en el script

var increment = 5; // Este valor será reemplazado por Python

try {
    // Verificar que hay un documento abierto
    if (app.documents.length == 0) {
        // No hacer nada si no hay documento abierto
    } else {
        // Obtener el color actual
        var currentColor = app.foregroundColor;
        var hsb = currentColor.hsb;
        
        // Calcular nuevo valor de BRILLO (0-100%)
        var newBrightness = hsb.brightness + increment;
        
        // Limitar al rango 0-100
        if (newBrightness > 100) newBrightness = 100;
        if (newBrightness < 0) newBrightness = 0;
        
        // Crear nuevo color con el brillo modificado
        var newColor = new SolidColor();
        newColor.hsb.hue = hsb.hue;
        newColor.hsb.saturation = hsb.saturation;
        newColor.hsb.brightness = newBrightness;
        
        // Aplicar el nuevo color
        app.foregroundColor = newColor;
    }
} catch(e) {
    // Error silencioso
}
