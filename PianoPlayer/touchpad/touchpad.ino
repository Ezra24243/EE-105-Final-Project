
void setup() {
  Serial.begin(9600);
  analogReadResolution(12);
}

void loop() {
  pinMode(A0, INPUT);
  delay(5);
  int inputValue = analogRead(A0);

  pinMode(A0, INPUT_PULLUP);
  delay(5);
  int pullupValue = analogRead(A0);

  float voltage = pullupValue * (3.3 / 4095.0);

  if (voltage >= 2.90) {
    if (inputValue >= 4000) {
      Serial.println("S1");
    }
    else {
      Serial.println("S0");
    }
  }
  else if (voltage >= 2.30) {
    Serial.println("S4");
  }
  else if (voltage >= 2.03) {
    Serial.println("S7");
  }
  else if (voltage >= 1.80) {
    Serial.println("S2");
  }
  else if (voltage >= 1.50) {
    Serial.println("S5");
  }
  else if (voltage >= 1.27) {
    Serial.println("S8");
  }
  else if (voltage >= 0.99) {
    Serial.println("S3");
  }
  else if (voltage >= 0.40) {
    Serial.println("S6");
  }
  else {
    Serial.println("S9");
  }

  delay(50);
}
