class UserManager:
    def get_user(self, username: str):
        raise NotImplementedError

    def login(self, username: str, password: str) -> "Token":
        """Validate credentials and create an active token for the user."""
        user = self.get_user(username)
        if user is None or not user.check_password(password):
            raise ValueError(f"Authentication Failed: user={username}, pwd={password}")

        token = Token()
        self.active_tokens[username] = token
        return token

    def authenticate(self, username: str, token: str) -> bool:
        """Validate that the supplied token belongs to the user and has not expired."""
        user = self.get_user(username)
        saved_token = self.active_tokens.get(username)

        if user is None or saved_token is None:
            raise ValueError("Authentication Failed: token incorrect")

        if saved_token.token != token or saved_token.is_expire():
            raise ValueError("Authentication Failed: token incorrect")

        return True

    def logout(self, username: str, token: str) -> None:
        """Remove the active token after a successful authentication check."""
        self.authenticate(username, token)
        self.active_tokens.pop(username, None)
