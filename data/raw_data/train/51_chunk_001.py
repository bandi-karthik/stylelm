import secrets
import time
from typing import Dict, Optional
import os


def get_current_time() -> float:
    return time.time()


# This class is provided for you to use in your codes
# Nothing needs to be changed in this class
class Token:
    def __init__(self, expiry_duration=3600*24):  # Default expiry: 1 day
        self.token = self._generate_token()  # the type of self.token is str
        self.expire_date = get_current_time() + expiry_duration  # Expiry timestamp

    def _generate_token(self):  # No need to call this function in your codes
        return secrets.token_hex(16)

    def is_expire(self) -> bool:
        return get_current_time() > self.expire_date  # Returns True if token expired


# TODO: Implement the following classes
class User:
    def __init__(self, username: str, password: str, email: Optional[str]=None, address: Optional[str]=None):
        self.username = username
        self.password = password
        self.email = email
        self.address = address
        # self.token = token

    def update_profile(self, email: Optional[str]=None, address: Optional[str]=None):
        self.email=email
        self.address=address

    def get_profile(self) -> Dict[str, Optional[str]]:
        return {"username":self.username,"email":self.email,"address":self.address}
    
    def check_password(self, password:str) -> bool:
        if password == self.password:
            return True
        else:
            return False


class UserManager:
    def __init__(self):
        self.save_file_name = "user_database.txt"
        # disctionary to store the active tokens.
        self.active_tokens = {}
        # if the file exists ignoring the creation, if not will create one and close.
        if os.path.exists("user_database.txt"):
            pass
        else:
            f = open('user_database.txt','x')
            f.close()
        f=open('user_database.txt','r')

        # storing the available users 
        self.available_info=[]
        for i in f:
            line = i.strip().split(' ')
            self.available_info.append(line)
        f.close()

    def __del__(self):
        pass
