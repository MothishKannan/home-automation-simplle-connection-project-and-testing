import paho.mqtt.client as mqtt
import time
import random

# this is details of mqtt broker .....
broker= "broker.hivemq.com"
PORT = 1883
TOPIC = "mothish/iot/test"
# client details to connect
client = mqtt.Client()
client.connect(broker, PORT, 60)

while True: 
    # this will generate random valuess
    val = random.randint(20,40)
    client.publish(TOPIC, val)
    print("Published :", val)
    time.sleep(2)