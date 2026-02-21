
from pythonosc import udp_client

class TelemetryBridge:
    def __init__(self, ip="127.0.0.1", port=7110):
        self.client = udp_client.SimpleUDPClient(ip, port)
        print(f"📡 OSC Bridge ativa: {ip}:{port}")

    def send_metrics(self, h0, h1, anomaly_score=0.0):
        self.client.send_message("/tda/entropy/h0", float(h0))
        self.client.send_message("/tda/entropy/h1", float(h1))
        self.client.send_message("/ai/anomaly", float(anomaly_score))

    def trigger_sync(self, key):
        self.client.send_message("/sync/update", str(key))

if __name__ == "__main__":
    TelemetryBridge().send_metrics(0.5, 0.8, 0.1) # Teste
