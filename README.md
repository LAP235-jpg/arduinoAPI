Este projeto consiste em uma estação meteorológica que utiliza Arduino para exibir informações em um display e Python para obter dados de temperatura, data e hora.

Funcionalidades
Exibição da temperatura atual.
Exibição da data atual.
Exibição da hora em tempo real.
Comunicação entre Python e Arduino através da porta serial.
  Atualização automática das informações.
Tecnologias Utilizadas
Python 
Arduino 
Comunicação Serial (USB)
API de clima (se utilizada)
Display LCD/OLED (se utilizado)
Como Funciona
O script Python coleta a temperatura e obtém a data e hora do sistema.
Os dados são enviados para o Arduino pela comunicação serial.
O Arduino recebe as informações e as exibe no display.
