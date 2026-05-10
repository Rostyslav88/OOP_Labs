import asyncio
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String
from sqlalchemy.future import select

Base = declarative_base()

class NetworkNode(Base):
    __tablename__ = 'telecom_nodes'
    id = Column(Integer, primary_key=True)
    ip_address = Column(String, unique=True, nullable=False)
    status = Column(String, default="unknown")

class NodeDatabaseManager:
    def __init__(self, db_url="sqlite+aiosqlite:///network_monitor.db"):
        self.engine = create_async_engine(db_url, echo=False)
        self.AsyncSessionLocal = sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )

    async def init_database(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.drop_all)
            await conn.run_sync(Base.metadata.create_all)

    async def populate_nodes(self, count=12):
        async with self.AsyncSessionLocal() as session:
            nodes_to_add = [
                NetworkNode(ip_address=f"10.10.0.{i}", status="active") 
                for i in range(1, count + 1)
            ]
            session.add_all(nodes_to_add)
            await session.commit()

    async def print_all_nodes(self, message="Спиок вузлів"):
        print(f"\n--- {message} ---")
        async with self.AsyncSessionLocal() as session:
            result = await session.execute(select(NetworkNode))
            nodes = result.scalars().all()
            for node in nodes:
                print(f"[ID: {node.id:02d}] IP-адреса: {node.ip_address:<12} | Поточний статус: {node.status}")

    async def execute_monitoring(self):
        async with self.AsyncSessionLocal() as session:
            result = await session.execute(select(NetworkNode))
            nodes = result.scalars().all()
            
            for node in nodes:
                last_octet = int(node.ip_address.split('.')[-1])
                if last_octet % 2 == 0:
                    node.status = "offline"
                else:
                    node.status = "active"
                    
            await session.commit()

async def main():
    manager = NodeDatabaseManager()
    
    await manager.init_database()
    
    await manager.populate_nodes(14)
    
    await manager.print_all_nodes("Вузли до початку моніторингу (всі активні)")
    
    await manager.execute_monitoring()
    
    await manager.print_all_nodes("Вузли після імітації моніторингу (оновлені статуси)")

if __name__ == "__main__":
    asyncio.run(main())