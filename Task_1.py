import asyncio
import random
import time
import networkx as nx
import matplotlib.pyplot as plt

class DataPacket:
    def __init__(self, sender, receiver, payload_size, proto_type):
        self.sender = sender
        self.receiver = receiver
        self.payload_size = payload_size
        self.proto_type = proto_type
        self.path = []

class NetNode:
    def __init__(self, name):
        self.name = name
        self.links = []

    def link_to(self, target_node):
        if target_node not in self.links:
            self.links.append(target_node)
            target_node.links.append(self)

    async def transmit_packet(self, packet, simulator):
        await asyncio.sleep(random.uniform(0.05, 0.3))
        if random.random() < simulator.drop_rate:
            simulator.dropped += 1
            return
        await self.route_packet(packet, simulator)

    async def route_packet(self, packet, simulator):
        if self == packet.receiver:
            return
        if self in packet.path:
            return
        
        packet.path.append(self)
        
        for neighbor in self.links:
            if neighbor not in packet.path:
                await neighbor.transmit_packet(packet, simulator)

class Hub(NetNode):
    pass

class TCPHandler:
    name = "TCP"
    
    @staticmethod
    async def dispatch(sender, receiver, simulator):
        packet = DataPacket(sender, receiver, random.randint(200, 500), "TCP")
        await sender.transmit_packet(packet, simulator)

class UDPHandler:
    name = "UDP"
    
    @staticmethod
    async def dispatch(sender, receiver, simulator):
        packet = DataPacket(sender, receiver, random.randint(50, 200), "UDP")
        await sender.transmit_packet(packet, simulator)

class NetSimulator:
    def __init__(self):
        self.nodes = []
        self.drop_rate = random.uniform(0.10, 0.15)
        self.sent = 0
        self.dropped = 0
        self.total_duration = 0

    async def run_sim(self, protocol, count=5):
        for _ in range(count):
            sender, receiver = random.sample(self.nodes, 2)
            start_time = time.time()
            self.sent += 1
            await protocol.dispatch(sender, receiver, self)
            self.total_duration += time.time() - start_time

    def print_stats(self):
        if self.sent == 0:
            print("Пакети не відправлялися.")
            return
            
        avg_duration = self.total_duration / self.sent
        loss_percentage = (self.dropped / self.sent) * 100
        
        if self.total_duration > 0:
            bandwidth = (self.sent - self.dropped) / self.total_duration
        else:
            bandwidth = 0
            
        print(f"Середній час передачі: {avg_duration:.4f} с")
        print(f"Втрати пакетів: {loss_percentage:.2f}%")
        print(f"Пропускна здатність: {bandwidth:.2f} пак/с")

    def draw_graph(self, title_text):
        graph = nx.Graph()
        for node in self.nodes:
            for neighbor in node.links:
                graph.add_edge(node.name, neighbor.name)
                
        layout = nx.spring_layout(graph)
        nx.draw(graph, pos=layout, with_labels=True, node_color="lightgreen", node_size=2500, font_size=10)
        plt.title(title_text)
        plt.show()

async def execute_star_topology():
    print("Моделювання зіркової топології...")
    sim = NetSimulator()
    central_hub = Hub("Router")
    clients = [NetNode(f"PC{i}") for i in range(1, 5)]
    
    sim.nodes = [central_hub] + clients

    for client in clients:
        central_hub.link_to(client)

    await sim.run_sim(TCPHandler, count=10)
    sim.print_stats()
    sim.draw_graph("Зіркова топологія (Star)")

async def execute_mesh_topology():
    print("\nМоделювання сіткової топології...")
    sim = NetSimulator()
    clients = [NetNode(f"PC{i}") for i in range(1, 7)]
    sim.nodes = clients

    for i in range(len(clients)):
        for j in range(i + 1, len(clients)):
            clients[i].link_to(clients[j])

    await sim.run_sim(UDPHandler, count=10)
    sim.print_stats()
    sim.draw_graph("Сіткова топологія (Mesh)")

async def main():
    await execute_star_topology()
    await execute_mesh_topology()

if __name__ == "__main__":
    asyncio.run(main())