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
