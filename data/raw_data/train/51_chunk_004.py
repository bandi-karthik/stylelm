class UserManager:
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
    
