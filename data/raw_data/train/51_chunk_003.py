class UserManager:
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
