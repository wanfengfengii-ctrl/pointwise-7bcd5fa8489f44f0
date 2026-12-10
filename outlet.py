class Outlet:
    def __init__(self, publish):
        self.publish = publish
        self.delivered = 0

    def send(self, receipt):
        self.publish(receipt.corrected)
        self.delivered += 1
        return receipt
