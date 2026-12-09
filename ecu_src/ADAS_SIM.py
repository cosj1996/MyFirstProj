class ADASimulator:

    def __init__(self):
        self.ecu_id: 0x726
        self.protocol = 'CAN'
        self.state = 'disconnected'
        self.message_count = 0
        self.session = 'default'

    def connect(self):
        self.state = "connected"
        print(f"ECU succesfully connected via {self.protocol}")

    def send_message(self, message):
        if self.state != "connected":
            return "Error: Not connected"
        self.message_count += 1
        return f"Sent: {message}"

    def service10(self):
        return self.session

    def service22(DID: str):
        return DID

    def get_stats(self):
        return f"ECU {self.ecu_id}: {self.message_count} messages sent"
