# MQTT Simple Publisher Project

# this is small project..i send random value to mqtt broker

# MQTT Details
- Broker name : broker.hivemq.com
- Port : 1883
- Topic I used : mothish/iot/test

## What the python file do
- this code is produce random no and connect every 2 sec and it is published in mqtt ..the published is shown in the  terminal

## How to run this code
1. inatall mqtt 
install paha mqtt


2. write the python code to connect and to give random values evry two sec
python home.mqtt.py



## Output I got
- In PowerShell it shows the numbers getting published every time.
- In MQTT Explorer I can see my topic and the values (like 111 or other random values).

This is just a basic code for checking MQTT working for the Home Assistant assignment