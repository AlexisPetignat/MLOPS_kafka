from kafka import KafkaConsumer

consumer = KafkaConsumer("exo1", bootstrap_servers="51.38.185.58")

for msg in consumer:
    print(msg.value.decode())
