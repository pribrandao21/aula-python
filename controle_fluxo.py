temperatura = int(input("Qual é a temperatura do sistema ? "))
if temperatura >= 80:
    print("Alerta: Alta temperatura!")
else:
    print("Temperatura normal")

temperatura = int(input("Qual é a temperatura do sistema ? "))

while temperatura < 80:
    print('Temperatura normal (', temperatura, 'ºC!). Continua monitoramento...')
    temperatura += 5


print('ALERTA: Temperatura elevada (',temperatura,'ºC!). Monitoramento encerrado.')

sensores = ["sensor 01","sensor 02","sensor 03","sensor 04"]
for sensor in sensores:
    print("Verificando o sensor:", sensor)

sensores = [
    {"nome": "Sensor 1", "temperatura": 25},
    {"nome": "Sensor 2", "temperatura": 31},
    {"nome": "Sensor 3", "temperatura": 24},
    {"nome": "Sensor 4", "temperatura": 35}
]

for sensor in sensores:
    if sensor["temperatura"] > 30:
        print(sensor["nome"], "-", sensor["temperatura"], "°C: ALERTA")
    else:
        print(sensor["nome"], "-", sensor["temperatura"], "°C: OK")
