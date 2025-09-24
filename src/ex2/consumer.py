from kafka import KafkaConsumer
import json
import numpy as np

consumer = KafkaConsumer("alexis_topic", bootstrap_servers="51.38.185.58")

for msg in consumer:
    data = json.loads(msg.value)["data"]
    np_data = np.array(data)
    print(np.sum(np_data))
