from kafka import KafkaProducer

producer = KafkaProducer(bootstrap_servers="51.38.185.58")
producer.send("exo1", b"cuckoo Alexis").get(timeout=100)
