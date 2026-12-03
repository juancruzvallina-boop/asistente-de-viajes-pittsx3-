
import pyttsx3

engine = pyttsx3.init("sapi5")
engine.setProperty("rate", 150)
engine.setProperty("volume", 1.0)

print("================================")
print("       ASISTENTE DE VIAJES")
print("================================")

engine.say("Hola, bienvenido a nuestra empresa de transporte.")
engine.runAndWait()

print("\n¿Qué vehículo necesitás?")
print("1. Automóvil")
print("2. Moto")
print("3. Camioneta")
print("4. Auto de lujo")
print("5. Minivan")
print("6. Micro")

opcion = input("\nElegí tu vehículo: ")

if opcion == "1":
    vehiculo = "Automóvil"
    precio_km = 500
    velocidad = 50

elif opcion == "2":
    vehiculo = "Moto"
    precio_km = 300
    velocidad = 45

elif opcion == "3":
    vehiculo = "Camioneta"
    precio_km = 700
    velocidad = 45

elif opcion == "4":
    vehiculo = "Auto de lujo"
    precio_km = 1200
    velocidad = 50

elif opcion == "5":
    vehiculo = "Minivan"
    precio_km = 900
    velocidad = 45

elif opcion == "6":
    vehiculo = "Micro"
    precio_km = 1500
    velocidad = 40

else:
    vehiculo = ""

if vehiculo != "":
    engine.say("Elegiste " + vehiculo)
    engine.runAndWait()

    print("\nAhora necesito algunos datos.")

    origen = input("¿Desde dónde salís?: ")
    destino = input("¿A dónde querés ir?: ")

    distancia = float(input("¿Cuántos kilómetros hay hasta el destino?: "))

    personas = int(input("¿Cuántas personas viajan?: "))

    # Cálculos
    tiempo = distancia / velocidad
    precio = distancia * precio_km

    # Convertir horas a minutos
    minutos = tiempo * 60

    print("\n================================")
    print("         RESUMEN DEL VIAJE")
    print("================================")

    print("Vehículo:", vehiculo)
    print("Origen:", origen)
    print("Destino:", destino)
    print("Distancia:", distancia, "km")
    print("Pasajeros:", personas)
    print("Tiempo estimado:", round(minutos), "minutos")
    print("Precio estimado: $", precio)

    engine.say("El viaje desde " + origen + " hasta " + destino)
    engine.runAndWait()

    engine.say("La distancia es de " + str(distancia) + " kilómetros.")
    engine.runAndWait()

    engine.say("El tiempo estimado es de " + str(round(minutos)) + " minutos.")
    engine.runAndWait()

    engine.say("El precio aproximado es de " + str(precio) + " pesos.")
    engine.runAndWait()

    engine.say("Gracias por utilizar nuestro servicio.")
    engine.runAndWait()

else:
    print("La opción elegida no es válida.")
    engine.say("La opción elegida no es válida.")
    engine.runAndWait()

print("\nPrograma finalizado.")
