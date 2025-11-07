// ============================================
// Controlador - Arduino Nano
// Encoder + 5 Botones (Switch + 4 externos)
// VERSIÓN SIMPLE - Lógica en Python
// ============================================

// Pines del Encoder
#define ENCODER_DT  2  // Pin DT del encoder (B)
#define ENCODER_CLK 3  // Pin CLK del encoder (A)
#define ENCODER_SW  4  // Switch del encoder (BTN0)

// Pines de los Pulsadores
#define BTN1    5  // Pulsador 1
#define BTN2    6  // Pulsador 2
#define BTN3    7  // Pulsador 3
#define BTN4    8  // Pulsador 4

// LED indicador externo (general)
#define LED_PIN     A1  // Pin A1 como salida digital

// LEDs individuales para cada botón
#define LED_BTN1    9   // LED para BTN1
#define LED_BTN2    10  // LED para BTN2
#define LED_BTN3    11  // LED para BTN3
#define LED_BTN4    12  // LED para BTN4

// Variables del Encoder con Filtrado MEJORADO
int clkState;
int clkLastState;
unsigned long lastEncoderChange = 0;
const unsigned long encoderDebounce = 2; // Reducido de 5 a 2ms para mayor sensibilidad

// Acumulador de movimientos - MEJORADO
int moveAccumulator = 0;
unsigned long lastMoveTime = 0;
const unsigned long moveTimeout = 50; // Reducido de 100 a 50ms para respuesta más rápida

// Variables de los botones (BTN0=switch, BTN1-4=externos)
unsigned long lastDebounceTime[5] = {0, 0, 0, 0, 0};
unsigned long debounceDelay = 50;
int buttonState[5] = {HIGH, HIGH, HIGH, HIGH, HIGH};
int lastButtonState[5] = {HIGH, HIGH, HIGH, HIGH, HIGH};

// Variables para el LED indicador
bool ledState = false;

// Variables para LEDs de botones
bool ledBtnStates[4] = {false, false, false, false}; // Estados de LED1-4

// ============================================
// SETUP
// ============================================
void setup() {
  Serial.begin(9600);
  
  // Configurar pines del encoder
  pinMode(ENCODER_CLK, INPUT_PULLUP);
  pinMode(ENCODER_DT, INPUT_PULLUP);
  pinMode(ENCODER_SW, INPUT_PULLUP);
  
  // Configurar pines de los pulsadores
  pinMode(BTN1, INPUT_PULLUP);
  pinMode(BTN2, INPUT_PULLUP);
  pinMode(BTN3, INPUT_PULLUP);
  pinMode(BTN4, INPUT_PULLUP);
  
  // Configurar LED general
  pinMode(LED_PIN, OUTPUT);
  digitalWrite(LED_PIN, HIGH); // Apagar LED inicialmente
  
  // Configurar LEDs de botones
  pinMode(LED_BTN1, OUTPUT);
  pinMode(LED_BTN2, OUTPUT);
  pinMode(LED_BTN3, OUTPUT);
  pinMode(LED_BTN4, OUTPUT);
  
  // Apagar todos los LEDs de botones
  digitalWrite(LED_BTN1, LOW);
  digitalWrite(LED_BTN2, LOW);
  digitalWrite(LED_BTN3, LOW);
  digitalWrite(LED_BTN4, LOW);
  
  clkLastState = digitalRead(ENCODER_CLK);
  
  // Mensaje de inicio
  Serial.println("READY");
  Serial.println("INFO:Arduino Nano - Photoshop Controller v2.1");
  Serial.println("INFO:Pins: DT=D2, CLK=D3, SW=D4, BTN1=D5, BTN2=D6, BTN3=D7, BTN4=D8");
  Serial.println("INFO:LEDs: BTN1=D9, BTN2=D10, BTN3=D11, BTN4=D12, General=A1");
  Serial.println("INFO:Encoder: Sensibilidad mejorada (2ms debounce, 50ms timeout)");
  
  // Secuencia de inicio: Todos los LEDs
  startupSequence();
}

// ============================================
// LOOP PRINCIPAL
// ============================================
void loop() {
  // Leer encoder
  readEncoderFiltered();
  
  // Leer pulsadores
  checkButtons();
  
  // Procesar comandos desde Python
  if (Serial.available() > 0) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    processSerialCommand(cmd);
  }
  
  // Procesar movimientos acumulados del encoder
  if (millis() - lastMoveTime > moveTimeout && moveAccumulator != 0) {
    int netMovement = 0;
    
    if (moveAccumulator > 0) {
      netMovement = 1;
    } else if (moveAccumulator < 0) {
      netMovement = -1;
    }
    
    if (netMovement != 0) {
      // Enviar evento de encoder
      Serial.print("ENCODER:");
      Serial.println(netMovement);
      
      // Parpadeo rápido para encoder (misma velocidad que el movimiento)
      encoderBlink();
    }
    
    moveAccumulator = 0;
  }
  
  delay(1); // Reducido de 2 a 1ms para mayor frecuencia de lectura
}

// ============================================
// LEER ENCODER CON FILTRADO MEJORADO
// ============================================
void readEncoderFiltered() {
  if (millis() - lastEncoderChange < encoderDebounce) {
    return;
  }
  
  clkState = digitalRead(ENCODER_CLK);
  
  if (clkState != clkLastState) {
    lastEncoderChange = millis();
    lastMoveTime = millis();
    
    int dtState = digitalRead(ENCODER_DT);
    
    // Acumular movimiento según la dirección
    if (dtState != clkState) {
      moveAccumulator++; // Giro derecha
    } else {
      moveAccumulator--; // Giro izquierda
    }
    
    clkLastState = clkState;
  }
}

// ============================================
// VERIFICAR PULSADORES
// ============================================
void checkButtons() {
  int buttons[5] = {ENCODER_SW, BTN1, BTN2, BTN3, BTN4};
  
  for (int i = 0; i < 5; i++) {
    int reading = digitalRead(buttons[i]);
    
    if (reading != lastButtonState[i]) {
      lastDebounceTime[i] = millis();
    }
    
    if ((millis() - lastDebounceTime[i]) > debounceDelay) {
      if (reading != buttonState[i]) {
        buttonState[i] = reading;
        
        // Enviar eventos de presionado (LOW) y liberado (HIGH)
        if (buttonState[i] == LOW) {
          // Botón presionado
          Serial.print("BTN:");
          Serial.println(i);
          
          // Patrón LED según el botón
          if (i == 0) {
            // BTN0 (Switch): Doble parpadeo
            doubleBlink();
          } else {
            // BTN1-4: Un solo parpadeo para todos
            singleBlink();
          }
        } else {
          // Botón liberado - enviar evento RELEASE
          Serial.print("BTN_RELEASE:");
          Serial.println(i);
        }
      }
    }
    
    lastButtonState[i] = reading;
  }
}

// ============================================
// PROCESAR COMANDOS DESDE PYTHON
// ============================================
void processSerialCommand(String cmd) {
  // PRIMERO verificar comando ALL_OFF antes que los individuales
  if (cmd == "LED_BTN:ALL_OFF") {
    // Apagar todos los LEDs de botones
    digitalWrite(LED_BTN1, LOW);
    digitalWrite(LED_BTN2, LOW);
    digitalWrite(LED_BTN3, LOW);
    digitalWrite(LED_BTN4, LOW);
    ledBtnStates[0] = false;
    ledBtnStates[1] = false;
    ledBtnStates[2] = false;
    ledBtnStates[3] = false;
    Serial.println("ACK:LED_BTN_ALL_OFF");
    
  } else if (cmd.startsWith("LED_BTN:")) {
    // Comandos para LEDs de botones individuales
    // Formato: LED_BTN:1:ON o LED_BTN:2:OFF
    int firstColon = cmd.indexOf(':');
    int secondColon = cmd.indexOf(':', firstColon + 1);
    
    if (firstColon > 0 && secondColon > 0) {
      int btnNum = cmd.substring(firstColon + 1, secondColon).toInt();
      String state = cmd.substring(secondColon + 1);
      
      if (btnNum >= 1 && btnNum <= 4) {
        int ledPin = LED_BTN1 + (btnNum - 1); // D9, D10, D11, D12
        
        if (state == "ON") {
          digitalWrite(ledPin, HIGH);
          ledBtnStates[btnNum - 1] = true;
          Serial.print("ACK:LED_BTN");
          Serial.print(btnNum);
          Serial.println("_ON");
        } else if (state == "OFF") {
          digitalWrite(ledPin, LOW);
          ledBtnStates[btnNum - 1] = false;
          Serial.print("ACK:LED_BTN");
          Serial.print(btnNum);
          Serial.println("_OFF");
        }
      }
    }
    
  } else if (cmd == "LED:ON") {
    digitalWrite(LED_PIN, LOW); // Encender LED
    ledState = true;
    Serial.println("ACK:LED_ON");
    
  } else if (cmd == "LED:OFF") {
    digitalWrite(LED_PIN, HIGH); // Apagar LED
    ledState = false;
    Serial.println("ACK:LED_OFF");
    
  } else if (cmd.startsWith("LED:BLINK:")) {
    int times = cmd.substring(10).toInt();
    blinkLED(times);
    Serial.println("ACK:LED_BLINK");
    
  } else if (cmd.startsWith("LED:PULSE")) {
    pulseLED();
    Serial.println("ACK:LED_PULSE");
    
  } else if (cmd == "LED:ENCODER") {
    encoderBlink();
    Serial.println("ACK:LED_ENCODER");
    
  } else if (cmd == "LED:DOUBLE") {
    doubleBlink();
    Serial.println("ACK:LED_DOUBLE");
    
  } else if (cmd == "LED:SINGLE") {
    singleBlink();
    Serial.println("ACK:LED_SINGLE");
    
  } else if (cmd == "STATUS") {
    Serial.print("LED:");
    Serial.println(ledState ? "ON" : "OFF");
    Serial.print("LED_BTN:");
    for (int i = 0; i < 4; i++) {
      Serial.print(ledBtnStates[i] ? "1" : "0");
    }
    Serial.println();
    
  } else if (cmd == "PING") {
    Serial.println("PONG");
    
  } else {
    Serial.print("ERROR:Unknown command: ");
    Serial.println(cmd);
  }
}

// ============================================
// PATRONES DE LED
// ============================================

// Secuencia de inicio
void startupSequence() {
  // Encender todos los LEDs de botones secuencialmente
  for (int i = 0; i < 4; i++) {
    digitalWrite(LED_BTN1 + i, HIGH);
    delay(100);
  }
  
  delay(200);
  
  // Apagarlos secuencialmente
  for (int i = 0; i < 4; i++) {
    digitalWrite(LED_BTN1 + i, LOW);
    delay(100);
  }
  
  // Parpadeos del LED general
  for (int i = 0; i < 2; i++) {
    digitalWrite(LED_PIN, LOW);  // ON
    delay(100);
    digitalWrite(LED_PIN, HIGH); // OFF
    delay(100);
  }
}

// Parpadeo estándar (para comandos externos)
void blinkLED(int times) {
  bool prevState = ledState;
  
  for (int i = 0; i < times; i++) {
    digitalWrite(LED_PIN, LOW);  // ON
    delay(100);
    digitalWrite(LED_PIN, HIGH); // OFF
    delay(100);
  }
  
  // Restaurar estado anterior
  if (prevState) {
    digitalWrite(LED_PIN, LOW);
  }
}

// Un solo parpadeo (para BTN1-4)
void singleBlink() {
  bool prevState = ledState;
  
  digitalWrite(LED_PIN, LOW);  // ON
  delay(80);
  digitalWrite(LED_PIN, HIGH); // OFF
  delay(80);
  
  // Restaurar estado anterior
  if (prevState) {
    digitalWrite(LED_PIN, LOW);
  }
}

// Doble parpadeo (para BTN0 - Switch)
void doubleBlink() {
  bool prevState = ledState;
  
  // Primer parpadeo
  digitalWrite(LED_PIN, LOW);  // ON
  delay(80);
  digitalWrite(LED_PIN, HIGH); // OFF
  delay(80);
  
  // Segundo parpadeo
  digitalWrite(LED_PIN, LOW);  // ON
  delay(80);
  digitalWrite(LED_PIN, HIGH); // OFF
  delay(80);
  
  // Restaurar estado anterior
  if (prevState) {
    digitalWrite(LED_PIN, LOW);
  }
}

// Parpadeo rápido para encoder (misma velocidad que el movimiento - 50ms)
void encoderBlink() {
  bool prevState = ledState;
  
  digitalWrite(LED_PIN, LOW);  // ON
  delay(50);  // Mismo tiempo que moveTimeout
  digitalWrite(LED_PIN, HIGH); // OFF
  
  // No hay delay adicional para maximizar la respuesta
  
  // Restaurar estado anterior
  if (prevState) {
    digitalWrite(LED_PIN, LOW);
  }
}

// Pulso corto (mantiene el estado base)
void pulseLED() {
  bool prevState = ledState;
  
  digitalWrite(LED_PIN, HIGH); // OFF
  delay(30);  // Pulso muy corto
  
  // Restaurar estado
  if (prevState) {
    digitalWrite(LED_PIN, LOW); // ON
  }
}