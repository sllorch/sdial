// Script para modificar la OPACIDAD de la capa actual
// El valor de incremento se define directamente en el script

var increment = 5; // Este valor será reemplazado por Python

try {
    if (app.documents.length > 0) {
        var doc = app.activeDocument;
        if (doc.activeLayer) {
            // Obtener opacidad actual (0-100)
            var currentOpacity = doc.activeLayer.opacity;
            
            // Calcular nueva opacidad
            var newOpacity = currentOpacity + increment;
            
            // Limitar al rango 0-100
            if (newOpacity > 100) newOpacity = 100;
            if (newOpacity < 0) newOpacity = 0;
            
            // Aplicar nueva opacidad
            doc.activeLayer.opacity = newOpacity;
        }
    }
} catch(e) {
    // Error silencioso
}
