from sqlalchemy import Column, Integer,String,Text
from database import Base


#Bolg Table

class Blog(Base):
    __tablename__="blogs"

    id=Column(Integer,primary_key=True, index=True)
    title=Column(String)
    content=Column(Text)