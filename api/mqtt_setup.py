from AWSIoTPythonSDK.MQTTLib import AWSIoTMQTTClient

def get_mqtt_client():
    client_id = "Task_1"
    endpoint = "as10j2mi6tahl-ats.iot.eu-north-1.amazonaws.com"
    root_ca = "AmazonRootCA1.pem"
    private_key = "private.pem.key"
    certificate = "certificate.pem.crt"

    mqtt_client = AWSIoTMQTTClient(client_id)
    mqtt_client.configureEndpoint(endpoint, 8883)
    mqtt_client.configureCredentials(root_ca, private_key, certificate)

    # Optional configs
    mqtt_client.configureOfflinePublishQueueing(-1)
    mqtt_client.configureDrainingFrequency(2)
    mqtt_client.configureConnectDisconnectTimeout(10)
    mqtt_client.configureMQTTOperationTimeout(5)

    return mqtt_client
