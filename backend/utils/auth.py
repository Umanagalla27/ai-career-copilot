from passlib.context import CryptContext 
from jose import jwt 
from config import JWT_SECRET 

pwd = CryptContext(schemes=["bcrypt"]) 

def hash_password(p): return pwd.hash(p) 
def verify_password(p, h): return pwd.verify(p, h) 
def create_token(data): return jwt.encode(data, JWT_SECRET, algorithm="HS256") 
