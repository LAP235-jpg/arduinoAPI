#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x27, 16, 2);

String dados = "";

void setup() {

  Serial.begin(9600);

  lcd.init();
  lcd.backlight();
}

void loop() {

  while (Serial.available()) {

    char c = Serial.read();

    if (c == '\n') {

      int separador = dados.indexOf('|');

      String temperatura = dados.substring(0, separador);
      String hora = dados.substring(separador + 1);
      

      lcd.clear();

      // PRIMEIRA LINHA
      lcd.setCursor(0, 0);
      lcd.print(temperatura);
      lcd.print((char)223);
      lcd.print("C");

      

      // SEGUNDA LINHA
      lcd.setCursor(0, 1);
      lcd.print(hora);

      dados = "";

    } else {

      dados += c;
    }
  }
}