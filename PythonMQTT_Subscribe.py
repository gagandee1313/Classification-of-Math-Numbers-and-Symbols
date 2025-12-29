import paho.mqtt.client as mqtt
from time import strftime

# MQTT Broker IP
mqtt_broker_ip = "172.20.10.2"
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)

# File handling for unique filenames
with open("number.txt", 'r') as f:
    number = f.read().strip()
    FILE_NAME = f"{number}.csv"

with open("number.txt", 'w') as f:
    f.write(str(int(number) + 1))

# Initialize CSV file with headers
with open(FILE_NAME, 'a') as writeFile:
    writeFile.write("date,time,AX,AY,AZ,GX,GY,GZ\n")


# List to store sensor values
data_values = []

# Callback when connected to MQTT broker
def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT Broker!", str(rc))
    topics = ["esp8266/ax", "esp8266/ay", "esp8266/az", "esp8266/gx", "esp8266/gy", "esp8266/gz"]
    for topic in topics:
        client.subscribe(topic)

# Callback when a message is received
def on_message(client, userdata, msg):
    global data_values
    topic_map = {
        "esp8266/ax": 0, "esp8266/ay": 1, "esp8266/az": 2,
        "esp8266/gx": 3, "esp8266/gy": 4, "esp8266/gz": 5
    }
    
    if msg.topic in topic_map:
        index = topic_map[msg.topic]
        if len(data_values) <= index:
            data_values.extend([None] * (index - len(data_values) + 1))
        data_values[index] = float(msg.payload)
    
    # When all values are received, write to file
    if None not in data_values:
        with open(FILE_NAME, 'a') as writeFile:
            writeFile.write(f"{strftime('%Y-%m-%d,%H:%M:%S')},{','.join(map(str, data_values))}\n")
        print("Logged Data:", data_values)
        data_values = []

# Configure MQTT client
client.on_connect = on_connect
client.on_message = on_message
client.connect(mqtt_broker_ip, 1883)
client.loop_forever()
client.disconnect()
