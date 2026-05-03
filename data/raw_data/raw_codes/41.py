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

    def register(self, username: str, password: str, email: Optional[str]=None, address: Optional[str]=None):
        """
        Register a new user.
        * Ensure that the username is unique.
        * Raise an ValueError if the username is already taken.
        * Save the user information to the file.
        """
        f = open('user_database.txt','a')
        g = open('user_database.txt','r')
        k = g.readlines()
        for i in k:
            line = i.strip().split(' ')
            if line[0] == username:
                raise ValueError(f"Username already exists: {username}")
        # to handle the spaces in the address field , modifying the spaces with dollar symbol
        username = username.replace(' ','$')
        password = password.replace(' ','$')
        if email == None :
            email = 'None'
        else:
            email = email.replace(' ','$')
        if address == None:
            address = 'None'
        else:
            address = address.replace(' ','$')
        entry = username + ' ' + password + ' ' + email + ' ' + address
        f.write(entry + str('\n'))
                
        f.close()
        g.close()

    def get_user(self, username: str) -> User:
        """
        Retrieve the user information by username.
        * Return None if the user does not exist.
        * Return the User object if the user exists.
        """
        with open('user_database.txt', 'r') as f:
            for i in f:
                line = i.strip().split(' ')
                # changing the modified dollars back to spaces 
                line[0] = line[0].replace('$', ' ')
                line[1] = line[1].replace('$', ' ')
                line[2] = line[2].replace('$', ' ')
                line[3] = line[3].replace('$', ' ') 
                if line[0] == username:
                    return User(line[0], line[1], line[2], line[3])
        return None
    

    def login(self, username: str, password: str) -> Token:
        """
        Login the user.
        * Raise an ValueError if the username or password is incorrect.
        * Return a Token object if the login is successful.
        """
        # checking the user existance
        login_check = self.get_user(username)
        if login_check and login_check.check_password(password):
            
            login_check.token = Token()
            self.active_tokens[username] = login_check.token
            return login_check.token
        else:
            raise ValueError(f"Authentication Failed: user={username}, pwd={password}")
    

    def authenticate(self, username: str, token: str):
        """
        Authenticate the user.
        * raise an ValueError if the token is incorrect or expired.
        Hint: parameter token is a string, not a Token object.
        """
        # checking if the usr exist
        authenticate_check = self.get_user(username)
        
        # assigning a dummy token by calling token again so that, if the user is not logged in and has no token, the authentication will fail
        dummy_token = Token()
        dict_value = self.active_tokens.get(username,dummy_token)
        if  authenticate_check and dict_value.token == token and not dict_value.is_expire():
            return True
        else:
            raise ValueError(f"Authentication Failed: token incorrect")
    
    def logout(self, username: str, token: str):
        """
        Logout the user.
        * Check the authentication first.
        * Raise an ValueError if the token is incorrect or expired.
        * Remove the token from the user.
        """
        logout_check = self.get_user(username)
        if self.authenticate(username,token)  :
            self.active_tokens.pop(username)
            logout_check.token = None
            
        else:
            raise ValueError(f"Authentication Failed: token incorrect")

    def edit_profile(self, username: str, email: Optional[str]=None, address: Optional[str]=None, token: Optional[str]=None):
        """
        Edit the user profile.
        * Check the authentication first.
        * Raise an ValueError if the token is incorrect or expired.
        * Update the user information.
        * Save the user information to the file.
        """
        if not self.authenticate(username,token):
            raise ValueError(f"hi Authentication Failed: token incorrect")
        else: 
            edit_check = self.get_user(username)
            edit_check.update_profile(email,address)

            # replacing the existing file with new lines , where the edit user is not present
            with open('user_database.txt','r') as f:
                new_lines = []
                for i in f:
                    line = i.strip().split(' ')
                    if line[0] != edit_check.username:
                        new_lines.append(i)
            with open('user_database.txt','w') as f:
                f.writelines(new_lines)

            # calling register to again insert the edited user with updated details
            self.register(edit_check.username,edit_check.password,edit_check.email,edit_check.address)

    def get_profile(self, username: str, token: Optional[str]=None) -> Dict[str, Optional[str]]:
        """
        Retrieve the user profile.
        * Check the authentication first.
        * Raise an ValueError if the token is incorrect or expired.
        * Return the user profile.
        """
        if not self.authenticate(username,token):
            raise ValueError(f"Authentication Failed: token incorrect")
        else:
            profile_check = self.get_user(username)
            e = profile_check.get_profile()
            return e
    