#Exercício 4 — Identificação de sensores em situação de alerta
# sensores = ["sensor 01", "sensor 02", "sensor 03", "sensor 04", "sensor 05"]
# for sensor in sensores:
 #    print("Verificando o sensor:", sensor)

#sensores = [
 #    {"nome": "Sensor 1", "temperatura": 25},
 #    {"nome": "Sensor 2", "temperatura": 31},
  
  #  {"nome": "Sensor 3", "temperatura": 24},
 #   {"nome": "Sensor 4", "temperatura": 35}
#]

# for sensor in sensores:
 #    if sensor["temperatura"] > 30:
 #        print(sensor["nome"], "-", sensor["temperatura"], "°C: ALERTA")
 #    else:
 #        print(sensor["nome"], "-", sensor["temperatura"], "°C: OK")

#Exercício 5 — Monitoramento de equipamentos
#equipamentos = [
 #   {"nome": "Equipamento 01", "temperatura": 25, "status": ""},
  #  {"nome": "Equipamento 02", "temperatura": 31, "status": ""},
   # {"nome": "Equipamento 03", "temperatura": 24, "status": ""},
    #{"nome": "Equipamento 04", "temperatura": 35, "status": ""}
#]

#for equipamento in equipamentos:
 #   if equipamento["temperatura"] > 30:
  #      equipamento["status"] = "ALERTA"
   # else:
    #    equipamento["status"] = "NORMAL"

   # print(equipamento["nome"], "-", equipamento["status"])


#Exercício 6 — Central de monitoramento
equipamentos = [
    {"nome": "Servidor 01", "temperatura": 25, "umidade": 50, "status": ""},
    {"nome": "Servidor 02", "temperatura": 32, "umidade": 55, "status": ""},
    {"nome": "Servidor 03", "temperatura": 27, "umidade": 75, "status": ""},
    {"nome": "Servidor 04", "temperatura": 28, "umidade": 60, "status": ""},
    {"nome": "Servidor 05", "temperatura": 35, "umidade": 80, "status": ""}
]

for equipamento in equipamentos:
    if equipamento["temperatura"] > 30 or equipamento["umidade"] > 70:
        equipamento["status"] = "ALERTA"
    else:
        equipamento["status"] = "NORMAL"

    print(equipamento["nome"], "-", equipamento["status"])

#Resposta : Servidor 05 - alerta.