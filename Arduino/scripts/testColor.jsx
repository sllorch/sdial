// Script de prueba para verificar que la integración funciona
// Este script simplemente muestra un mensaje con el color actual

try {
    var currentColor = app.foregroundColor;
    var hsb = currentColor.hsb;
    
    var message = "Color actual (HSB):\n";
    message += "Hue: " + Math.round(hsb.hue) + "°\n";
    message += "Saturation: " + Math.round(hsb.saturation) + "%\n";
    message += "Brightness: " + Math.round(hsb.brightness) + "%";
    
    alert(message);
} catch(e) {
    alert("Error: " + e.message);
}
