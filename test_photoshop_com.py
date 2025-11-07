"""
Script de prueba para verificar la comunicación COM con Photoshop
"""
import win32com.client

try:
    print("Intentando conectar con Photoshop...")
    ps = win32com.client.Dispatch("Photoshop.Application")
    print("✅ Conexión exitosa!")
    
    # Obtener información de Photoshop
    print(f"Versión de Photoshop: {ps.Name}")
    
    # Probar un script simple
    test_script = """
    try {
        if (app.documents.length > 0) {
            alert("Photoshop está funcionando! Tienes " + app.documents.length + " documento(s) abierto(s)");
        } else {
            alert("Photoshop está funcionando! No hay documentos abiertos");
        }
    } catch(e) {
        alert("Error: " + e.message);
    }
    """
    
    print("Ejecutando script de prueba...")
    ps.DoJavaScript(test_script)
    print("✅ Script ejecutado correctamente!")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nPosibles causas:")
    print("1. Photoshop no está abierto")
    print("2. Photoshop no está configurado para scripts externos")
    print("\nSolución:")
    print("- Abre Photoshop")
    print("- Ve a Edit > Preferences > General")
    print("- Habilita 'Enable Remote Connections' si está disponible")
