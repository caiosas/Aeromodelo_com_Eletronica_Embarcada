# Aeromodelo com Eletrônica Embarcada Controlado por Bluetooth com Raspberry Pi Pico

## Integrantes

Caio Almeida - 23.00188-7
Enzo Arigoni - 22.01293-0
Marcus Miyamoto - 23.01288-9
Luiz Antônio Kastrupp - 23.01176-9

## Descrição do Projeto

Este projeto consiste no desenvolvimento de um aeromodelo controlado eletronicamente por meio de um aplicativo conectado via Bluetooth. O sistema utiliza uma Raspberry Pi Pico como unidade principal de controle, responsável por receber os comandos enviados pelo aplicativo, acionar os servomotores e controlar o ESC ligado ao motor brushless.

A propulsão do aeromodelo é realizada por um motor brushless 2217/7T 1250KV, acoplado a uma hélice de duas pás e controlado por um ESC Hobbywing Skywalker 40A. A alimentação principal é feita por uma bateria LiPo 3S de 2200mAh e 11,1V.

O projeto também utiliza um sensor DHT22 para medir temperatura e umidade. Essas informações são enviadas pela Raspberry Pi Pico ao aplicativo e exibidas na tela do celular.

## Vídeo de Demonstração

O vídeo de demonstração do funcionamento do projeto está disponível no arquivo:

[`demonstracao.mp4`](demonstracao.mp4)

## Funcionamento Geral

1. O usuário conecta o aplicativo ao módulo Bluetooth HC-08.
2. O aplicativo envia comandos para a Raspberry Pi Pico.
3. A Raspberry Pi Pico interpreta os comandos recebidos via UART.
4. Os servomotores são acionados por PWM para movimentação das superfícies do aeromodelo.
5. O ESC recebe sinal PWM da Pico e controla o motor brushless.
6. O sensor DHT22 realiza leituras de temperatura e umidade.
7. Os dados de temperatura e umidade são enviados de volta ao aplicativo.

## Lista de Materiais

| Quantidade | Componente |
|---:|---|
| 1 | Aeromodelo |
| 1 | Hélice de duas pás |
| 1 | Motor Brushless 2217/7T 1250KV |
| 1 | Bateria LiPo 3S 2200mAh 11,1V |
| 1 | ESC Hobbywing Skywalker 40A |
| 1 | Sensor de umidade e temperatura DHT22 |
| 1 | Raspberry Pi Pico |
| 1 | Módulo Bluetooth HC-08 |
| 2 | Servomotores |

## Ligações Principais

| Função | Ligação / Pino |
|---|---|
| Bluetooth HC-08 | UART0 |
| GP0 da Pico | TX da Pico para RX do HC-08 |
| GP1 da Pico | RX da Pico recebendo TX do HC-08 |
| Servo esquerdo | PWM no GP2 |
| Servo direito | PWM no GP3 |
| ESC / controle do motor | PWM no GP4 |
| Sensor DHT22 | DATA no GP5 |
| LED onboard | GP25 |

## Arquivos do Repositório

| Arquivo | Descrição |
|---|---|
| `README.md` | Documentação principal do projeto |
| `CodigoProjMicro.py` | Código da Raspberry Pi Pico em MicroPython |
| `App_Aeromodelo_Bluetooth.aia` | Projeto do aplicativo no MIT App Inventor |
| `diagrama_de_blocos_aeromodelo_bluetooth.png` | Diagrama de blocos do sistema |
| `demonstracao.mp4` | Vídeo demonstrativo do projeto |
| `lista_de_materiais.md` | Lista de materiais em Markdown |
| `trava servo sup.STL` | Peça modelada no SolidWorks |

## Código da Raspberry Pi Pico

O arquivo `CodigoProjMicro.py` realiza as seguintes funções principais:

- Comunicação Bluetooth via UART;
- Recebimento dos comandos enviados pelo aplicativo;
- Controle dos servomotores por PWM;
- Controle do ESC por PWM;
- Leitura do sensor DHT22;
- Envio de temperatura e umidade para o aplicativo.

## Aplicativo

O aplicativo foi desenvolvido no MIT App Inventor e está disponível no arquivo `App_Aeromodelo_Bluetooth.aia`.

Funções principais do aplicativo:

- Conectar ao módulo Bluetooth;
- Enviar comandos de controle para a Raspberry Pi Pico;
- Controlar os servomotores;
- Controlar o ESC/motor;
- Exibir temperatura e umidade recebidas do sensor DHT22.

## Como Executar

### Raspberry Pi Pico

1. Instalar o MicroPython na Raspberry Pi Pico.
2. Abrir o arquivo `CodigoProjMicro.py` em uma IDE compatível, como Thonny.
3. Enviar o arquivo para a placa.
4. Caso deseje execução automática, salvar o arquivo na Pico como `main.py`.

### Aplicativo

1. Abrir o MIT App Inventor.
2. Importar o arquivo `App_Aeromodelo_Bluetooth.aia`.
3. Compilar ou instalar o aplicativo no celular.
4. Parear o celular com o módulo Bluetooth.
5. Abrir o app e conectar pelo botão de conexão Bluetooth.
