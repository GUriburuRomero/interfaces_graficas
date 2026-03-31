from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False) # En apps reales, use hashing (bcrypt)
    greetings = relationship("Greeting", back_populates="owner")

class Greeting(Base):
    __tablename__ = 'greetings'
    id = Column(Integer, primary_key=True)
    content = Column(String, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id')) # El vínculo
    owner = relationship("User", back_populates="greetings")

# Configuración de la base de datos SQLite
engine = create_engine('sqlite:///users.db')
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def register_user(username, password):
    session = Session()
    try:
        new_user = User(username=username, password=password)
        session.add(new_user)
        session.commit()
        return True
    except:
        return False
    finally:
        session.close()

def authenticate_user(username, password):
    session = Session()
    user = session.query(User).filter_by(username=username, password=password).first()
    session.close()
    return user is not None

def save_greeting(username, text):
    session = Session()
    user = session.query(User).filter_by(username=username).first()
    if user:
        new_greeting = Greeting(content=text, owner=user)
        session.add(new_greeting)
        session.commit()
    session.close()

def get_user_greetings(username):
    session = Session()
    user = session.query(User).filter_by(username=username).first()
    
    # 1. Preparamos una lista vacía para los textos
    textos_finales = []

    # 2. Si el usuario existe, extraemos sus saludos uno por uno
    if user:
        for saludo in user.greetings:
            textos_finales.append(saludo.content)

    session.close()
    return textos_finales