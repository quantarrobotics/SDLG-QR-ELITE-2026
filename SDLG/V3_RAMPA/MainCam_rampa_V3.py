from pybricks.hubs import InventorHub, PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch
from pybricks.iodevices import UARTDevice
from pybricks.tools import wait
state = 0
hub = InventorHub()
señal = 0
cronometro = StopWatch ()
MotorIZQ = Motor (Port.B, Direction.COUNTERCLOCKWISE)
MotorDER = Motor(Port.F, Direction.CLOCKWISE)
Movimiento = DriveBase (left_motor= MotorIZQ, right_motor= MotorDER, wheel_diameter=83, axle_track= 161)
rampita = Motor(Port.C, Direction.CLOCKWISE)
Ligas = Motor (Port.D, Direction.COUNTERCLOCKWISE)
Movimiento.settings (straight_speed= 1400, straight_acceleration= 2800)
Movimiento.use_gyro (True)
hub.imu.reset_heading(0)
rampita.run_time (-1000, 400)
Phub = PrimeHub()
MotorIZQ.settings(9000)
MotorDER.settings(8000)
uart = UARTDevice(Port.A, baudrate=115200, timeout=10)

def get_zone(cx, cy):
    limcx = 195
    limcy = 42
    if cx > limcx  and cy < limcy :
        return 4
    elif cx < limcx and 9 < cy < limcy-5:
        return 2
    elif cx > limcx and cy > limcy:
        return 3
    else:
        return 1
def mover_con_tiempo(Movimiento, velocidad, distancia_objetivo_mm, tiempo_max_ms):

    """
    Mueve el robot una distancia objetivo, pero pasa a la siguiente línea 
    si se acaba el tiempo máximo, incluso si no ha terminado de recorrerla.
    
    :param Movimiento: Objeto DriveBase asignado a la variable 'Movimiento'
    :param velocidad: Velocidad en mm/s
    :param distancia_objetivo_mm: Distancia que se desea recorrer en milímetros
    :param tiempo_max_ms: Tiempo límite en milisegundos
    """
    # Guardamos la posición inicial de distancia del robot
    distancia_inicial = Movimiento.distance()
    
    # Determinamos la dirección (positiva o negativa) según la distancia objetivo
    signo = 1 if distancia_objetivo_mm >= 0 else -1
    velocidad_ajustada = abs(velocidad) * signo
    
    # Iniciamos el movimiento continuo (no bloqueante)
    Movimiento.drive(velocidad_ajustada, 0)
    
    # Creamos e iniciamos el cronómetro
    cronometro = StopWatch()
    
    # Bucle que evalúa constantemente el progreso
    while True:
        # Calculamos cuánto llevamos recorrido desde el inicio de la función
        distancia_actual = abs(Movimiento.distance() - distancia_inicial)
        
        # 1. Condición de éxito: ¿Llegó a la distancia objetivo?
        if distancia_actual >= abs(distancia_objetivo_mm):
            break
            
        # 2. Condición de límite: ¿Se acabó el tiempo?
        if cronometro.time() >= tiempo_max_ms:
            break
            
        # Pequeña pausa de 10ms para liberar un poco al procesador del Hub
        wait(10)
        
    # Detenemos el robot al salir del bucle (ya sea por distancia o por tiempo)
    Movimiento.stop()
def parse_state(data):
    try:
        text = "".join(chr(b) for b in data).strip()
        lines = [l for l in text.split("\n") if l.startswith("S:")]
        if not lines:
            return None
        last = lines[-1]
        return last.split(":")[1]
    except Exception as e:
     print("ERROR:", e)
     return None
def giroscopio(velocidad, duracion_ms, kp=2.5):
    hub.imu.reset_heading(0)
    reloj = StopWatch()
    reloj.reset()
    rumbo_objetivo = hub.imu.heading()
    while reloj.time() < duracion_ms:
        error = rumbo_objetivo - hub.imu.heading()
        velocidad_giro = error * kp
        Movimiento.drive(velocidad, velocidad_giro)
        wait(1) 
    Movimiento.stop() 

def estado_1 () :
    Movimiento.straight (250) 
    Ligas.stop ()
    Movimiento.turn (45)
    Movimiento.straight (270)
    Movimiento.turn (45)
    Movimiento.straight (-380)
    rampita.run_time (1000, 400)
    Movimiento.straight(180)
    Movimiento.turn (-90)
    mover_con_tiempo(Movimiento, 1500, -650, 1500)
    wait(200)
    mover_con_tiempo(Movimiento, 1500, 20, 500)
    mover_con_tiempo(Movimiento, 1500, -50, 500)
    wait(2000)
    # empieza el ciclo
    while True:
        for i in range(4):
            print("ciclo:",i)
            ####################################################### CENTRO 20.00
            Ligas.run (1500)
            giroscopio(1500, 1300, kp = 20)
            # En la rampa
            wait(1000)
            Ligas.stop ()
            Movimiento.turn(-74)
            wait(100)
            mover_con_tiempo(Movimiento, 1500, 500, 500)
            # En la pared del medio ############################### IZQUIERDA 4.55
            Movimiento.turn(-72)
            mover_con_tiempo(Movimiento, 1500,10000, 1300)
            # En la pared del fondo
            Movimiento.turn (-70)
            mover_con_tiempo(Movimiento, 1500,10000, 700)
            #Esquina inferior derecha ############################# DERECHA 8.38
            Movimiento.turn(-72)
            Ligas.run(1400)
            mover_con_tiempo(Movimiento,1500,270,10000)
            giroscopio(1500,700,kp=3)
            wait(1200)
            Ligas.stop()
            # En la rampa denuevo ################################# 10.00
            Movimiento.turn(-85)
            wait(10)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la pared del medio ############################## IZQUIERDA 13.23
            Movimiento.turn(-73)
            mover_con_tiempo(Movimiento,1500,1000,1500)
            # En la pared del fondo
            Movimiento.turn(-70)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la esquina inferior derecha
            Ligas.run(450)
            wait(500)
            Ligas.stop()
            # Agarre
            Movimiento.straight(-180)
            Movimiento.turn(-90)
            mover_con_tiempo(Movimiento,1500,-1000,700)
            # Regresa al principio
        wait(500)

def estado_2 ():
  Ligas.run(1500)
  giroscopio(1500, 670,kp=12)
  Ligas.stop()
  Movimiento.turn (45)
  Movimiento.straight (300)
  Movimiento.turn (45)
  Movimiento.straight (-380)
  rampita.run_time (1000, 400)
  Movimiento.straight(180)
  Movimiento.turn (-90)
  mover_con_tiempo(Movimiento, 1500, -10000, 1200)
  wait (200)
  mover_con_tiempo(Movimiento, 1500, 20, 500)
  mover_con_tiempo(Movimiento, 1500, -50, 500)
  # empieza el ciclo
  while True:
    for i in range(4):
        print("ciclo:",i)
        ####################################################### CENTRO 20.00
        Ligas.run (1500)
        giroscopio(1500, 1300, kp = 20)
        # En la rampa
        wait(1150)
        Ligas.stop ()
        Movimiento.turn(-74)
        wait(100)
        mover_con_tiempo(Movimiento, 1500, 500, 500)
        # En la pared del medio ############################### IZQUIERDA 4.55
        Movimiento.turn(-72)
        mover_con_tiempo(Movimiento, 1500,10000, 1300)
        # En la pared del fondo
        Movimiento.turn (-70)
        mover_con_tiempo(Movimiento, 1500,10000, 700)
        #Esquina inferior derecha ############################# DERECHA 8.38
        Movimiento.turn(-72)
        Ligas.run(1400)
        mover_con_tiempo(Movimiento,1500,270,10000)
        giroscopio(1500,700,kp=3)
        wait(1350)
        Ligas.stop()
        # En la rampa denuevo ################################# 10.00
        Movimiento.turn(-85)
        wait(10)
        mover_con_tiempo(Movimiento,1500,1000,1000)
        # En la pared del medio ############################## IZQUIERDA 13.23
        Movimiento.turn(-73)
        mover_con_tiempo(Movimiento,1500,1000,1500)
        # En la pared del fondo
        Movimiento.turn(-70)
        mover_con_tiempo(Movimiento,1500,1000,1000)
        # En la esquina inferior derecha
        Ligas.run(450)
        wait(650)
        Ligas.stop()
        # Agarre
        Movimiento.straight(-180)
        Movimiento.turn(-90)
        mover_con_tiempo(Movimiento,1500,-1000,700)
        # Regresa al principio

def estado_3 ():
  Ligas.run(1500)
  giroscopio(1500, 700, kp=10)
  Ligas.stop()
  Movimiento.turn (-90)
  Movimiento.straight(-400)
  rampita.run_time (1000,500)
  Movimiento.straight (250)
  Movimiento.turn (90)
  mover_con_tiempo(Movimiento,1500, -600, 1000)
  wait(200)
  mover_con_tiempo(Movimiento, 1500, 20, 500)
  mover_con_tiempo(Movimiento, 1500, -50, 500)
  wait(1200)
  # empieza el ciclo
  while True:
    for i in range(4):
        print("ciclo:",i)
        ####################################################### CENTRO 20.00
        Ligas.run (1500)
        giroscopio(1500, 1300, kp = 15)
        # En la rampa
        wait(1300)
        Ligas.stop ()
        Movimiento.turn(-74)
        wait(100)
        mover_con_tiempo(Movimiento, 1500, 500, 500)
        # En la pared del medio ############################### IZQUIERDA 4.55
        Movimiento.turn(-72)
        mover_con_tiempo(Movimiento, 1500,10000, 1300)
        # En la pared del fondo
        Movimiento.turn (-70)
        mover_con_tiempo(Movimiento, 1500,10000, 700)
        #Esquina inferior derecha ############################# DERECHA 8.38
        Movimiento.turn(-72)
        Ligas.run(1400)
        mover_con_tiempo(Movimiento,1500,270,10000)
        giroscopio(1500,700,kp=3)
        wait(1400)
        Ligas.stop()
        # En la rampa denuevo ################################# 10.00
        Movimiento.turn(-85)
        wait(10)
        mover_con_tiempo(Movimiento,1500,1000,1000)
        # En la pared del medio ############################## IZQUIERDA 13.23
        Movimiento.turn(-73)
        mover_con_tiempo(Movimiento,1500,1000,1500)
        # En la pared del fondo
        Movimiento.turn(-70)
        mover_con_tiempo(Movimiento,1500,1000,1000)
        # En la esquina inferior derecha
        Ligas.run(450)
        wait(500)
        Ligas.stop()
        # Agarre
        Movimiento.straight(-180)
        Movimiento.turn(-90)
        mover_con_tiempo(Movimiento,1500,-1000,700)
        # Regresa al principio

def estado_4 ():
    Ligas.run (1500)
    giroscopio(1500, 1000, kp=10)
    wait (500)
    Movimiento.turn (-90)
    Ligas.stop ()
    Movimiento.straight (-400)
    rampita.run_time (1000,500)
    Movimiento.straight (250)
    Movimiento.turn (90)
    mover_con_tiempo(Movimiento, 1500, -650, 1500)
    wait(200)
    mover_con_tiempo(Movimiento, 1500, 20, 500)
    mover_con_tiempo(Movimiento, 1500, -50, 500)
    # empieza el ciclo
    while True:
        for i in range(4):
            print("ciclo:",i)
            ####################################################### CENTRO 20.00
            Ligas.run (1500)
            giroscopio(1500, 1400, kp = 15)
            # En la rampa
            wait(1300)
            Ligas.stop ()
            Movimiento.turn(-74)
            wait(100)
            mover_con_tiempo(Movimiento, 1500, 500, 500)
            # En la pared del medio ############################### IZQUIERDA 4.55
            Movimiento.turn(-72)
            mover_con_tiempo(Movimiento, 1500,10000, 1300)
            # En la pared del fondo
            Movimiento.turn (-70)
            mover_con_tiempo(Movimiento, 1500,10000, 700)
            #Esquina inferior derecha ############################# DERECHA 8.38
            Movimiento.turn(-72)
            Ligas.run(1400)
            mover_con_tiempo(Movimiento,1500,270,10000)
            giroscopio(1500,700,kp=3)
            wait(1400)
            Ligas.stop()
            # En la rampa denuevo ################################# 10.00
            Movimiento.turn(-85)
            wait(10)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la pared del medio ############################## IZQUIERDA 13.23
            Movimiento.turn(-73)
            mover_con_tiempo(Movimiento,1500,1000,1500)
            # En la pared del fondo
            Movimiento.turn(-70)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la esquina inferior derecha
            Ligas.run(450)
            wait(500)
            Ligas.stop()
            # Agarre
            Movimiento.straight(-180)
            Movimiento.turn(-90)
            mover_con_tiempo(Movimiento,1500,-1000,700)
            # Regresa al principio

wait(500)
print("Buscando datos de la cámara M-Vision...")

for i in range(20):
    if uart.waiting() > 0:
        datos_brutos = uart.read_all()
        numero_estado = parse_state(datos_brutos)
        try:
          if numero_estado is not None:
            print("Estado recibido de M-Vision:", numero_estado)
            numero_estado = numero_estado.strip("[]")
            partes = numero_estado.split(",")
            lista = [int(x) for x in partes]
            cx = lista[0]
            cy = lista[1]
            state = get_zone(cx, cy)
            print("El lugar morado es:", state)
         
        except Exception as e:
         print("ERROR:", e)
         wait(50)

if state == 1:
    print("ejecutando 1")
    estado_1 ()
elif state == 2:
    print("ejecutando 2")
    estado_2 ()
    wait(1500)
elif state == 3:
    print("ejecutando 3")
    estado_3 ()
    wait(1000)
elif state == 4:
    print("ejecutando 4")
    estado_4 ()
    wait(2000)
else:
    while True:
            ####################################################### CENTRO 20.00
            Ligas.run (1500)
            giroscopio(1500, 1300, kp = 20)
            # En la rampa
            wait(1000)            
            Ligas.stop ()
            Movimiento.turn(-74)
            wait(100)
            mover_con_tiempo(Movimiento, 1500, 500, 500)
            # En la pared del medio ############################### IZQUIERDA 4.55
            Movimiento.turn(-72)
            mover_con_tiempo(Movimiento, 1500,10000, 1300)
            # En la pared del fondo
            Movimiento.turn (-70)
            mover_con_tiempo(Movimiento, 1500,10000, 700)
            #Esquina inferior derecha ############################# DERECHA 8.38
            Movimiento.turn(-72)
            Ligas.run(1500)
            mover_con_tiempo(Movimiento,1500,270,10000)
            giroscopio(1500,700,kp=3)
            wait(1000)
            Ligas.stop()
            # En la rampa denuevo ################################# 10.00
            Movimiento.turn(-85)
            wait(10)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la pared del medio ############################## IZQUIERDA 13.23
            Movimiento.turn(-73)
            mover_con_tiempo(Movimiento,1500,1000,1500)
            # En la pared del fondo
            Movimiento.turn(-70)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la esquina inferior derecha
            Ligas.run(450)
            wait(500)
            Ligas.stop()
            # Agarre
            Movimiento.straight(-180)
            Movimiento.turn(-90)
            mover_con_tiempo(Movimiento,1500,-1000,700)
            #######################################################################
            ####################################################### CENTRO 20.00
            Ligas.run (1500)
            giroscopio(1500, 1380, kp = 20)
            wait(1200)            
            Ligas.stop ()
            # En la rampa
            Movimiento.turn(-74)
            wait(100)
            mover_con_tiempo(Movimiento, 1500, 500, 500)
            # En la pared del medio ############################### IZQUIERDA 4.55
            Movimiento.turn(-72)
            mover_con_tiempo(Movimiento, 1500,10000, 1300)
            # En la pared del fondo
            Movimiento.turn (-70)
            mover_con_tiempo(Movimiento, 1500,10000, 700)
            #Esquina inferior derecha ############################# DERECHA 8.38
            wait (400)
            Movimiento.turn(-72)
            Ligas.run(1400)
            mover_con_tiempo(Movimiento,1500,270,10000)
            giroscopio(1500,700,kp=3)
            wait(1000)
            Ligas.stop ()
            # En la rampa de nuevo
            Movimiento.turn(-85)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la pared del medio ############################## IZQUIERDA 13.23
            Movimiento.turn(-73)
            mover_con_tiempo(Movimiento,1500,1000,1500)
            # En la pared del fondo
            Movimiento.turn(-70)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la esquina inferior derecha
            Movimiento.turn(-72)
            Ligas.run(1400)
            mover_con_tiempo(Movimiento,1500,300,10000)
            giroscopio(1500,700,kp=3)
            wait(1000)
            Ligas.stop()
            # En la rampa denuevo ################################# 10.00
            Movimiento.turn(-85)
            wait(10)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la pared del medio ############################## IZQUIERDA 13.23
            Movimiento.turn(-73)
            mover_con_tiempo(Movimiento,1500,1000,1500)
            # En la pared del fondo
            Movimiento.turn(-70)
            mover_con_tiempo(Movimiento,1500,1000,1000)
            # En la esquina inferior derecha
            Ligas.run(450)
            wait(500)
            Ligas.stop()
            # Agarre
            Movimiento.straight(-180)
            Movimiento.turn(-90)
            mover_con_tiempo(Movimiento,1500,-1000,700)
Movimiento.stop()
