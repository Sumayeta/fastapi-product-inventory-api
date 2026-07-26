from database import Base
from sqlalchemy import Column,Integer,String, Float





class Products(Base):


    __tablename__ = "product"

    id = Column(Integer, primary_key= True, index= True)
    name =Column( String , index = True)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
