from database.database import engine
from models.chat import Chat
from database.database import Base
from models.message import Message

Base.metadata.create_all(bind=engine)

print("Tables created successfully")