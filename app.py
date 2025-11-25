
from sqlalchemy import create_engine, ForeignKey, Column, DateTime, String, CHAR, Integer
from sqlalchemy.orm import declarative_base 
from sqlalchemy.orm import sessionmaker


Base = declarative_base()


class Person(Base):

    __tablename__ = "people"

    id = Column("id",Integer, primary_key=True)
    firstname = Column("firstname", String, nullable=False)
    secondname= Column("secondname",String,nullable=False)
    age= Column("age",Integer, nullable=False)
    gender= Column("gender", CHAR, nullable=False)

    def __init__(self, id, firstname, secondname, age, gender):  # Fixed indentation
        self.id = id
        self.firstname = firstname
        self.secondname = secondname
        self.age = age
        self.gender = gender

    def __repr__(self):  # Fixed indentation
        return f"{self.firstname},{self.secondname},{self.age},{self.gender}"
    



class Thing(Base):

    __tablename__ = "things"

    tid = Column("tid",Integer, primary_key=True)
    name = Column("name", String, nullable=False)
    person_id = Column("person_id", Integer, ForeignKey("people.id")) #foreign key relationship to people table

    def __init__(self, id, name, person_id):  # Fixed indentation
        self.id = id
        self.name = name
        self.person_id = person_id

    def __repr__(self):  # Fixed indentation
        return f"{self.name},{self.person_id} and owned by {self.person_id}"


engine = create_engine("sqlite:///sqldb.db", echo=True) #creates db called sqldb and connects to it
Base.metadata.create_all(bind=engine) #Creeates the tables in the db using the classes we created

Session = sessionmaker(bind=engine)  # creates session to interact with db 
session = Session() #creates a session instance


person = Person(1, "Mike", "Mondo", 25, "Male")
person1 = Person(2, "Cate", "Njeri", 28, "Female")
person2 = Person(3, "Kevin", "Kitua", 27, "Male")

thing = Thing(1, "Laptop", 1)
thing1 = Thing(2, "Phone", 2)
thing2 = Thing(3, "Tablet", 3)

session.add_all([person, person1, person2])  #adds all the objects created 
session.add_all([thing, thing1, thing2])  #adds all the objects created
session.commit() #commits session to add changes to the db

"emmanuel.ndenga@student.moringaschool.com"

