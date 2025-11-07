// Script para modificar la SATURACIÓN del color foreground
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
        
        // Calcular nuevo valor de SATURACIÓN (0-100%)
        var newSaturation = hsb.saturation + increment;
        
        // Limitar al rango 0-100
        if (newSaturation > 100) newSaturation = 100;
        if (newSaturation < 0) newSaturation = 0;
        
        // Crear nuevo color con la saturación modificada
        var newColor = new SolidColor();
        newColor.hsb.hue = hsb.hue;
        newColor.hsb.saturation = newSaturation;
        newColor.hsb.brightness = hsb.brightness;
        
        // Aplicar el nuevo color
        app.foregroundColor = newColor;
    }
} catch(e) {
    // Error silencioso
}
