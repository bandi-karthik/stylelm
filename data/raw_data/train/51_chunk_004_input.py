from typing import Dict, Optional


class UserManager:
    def authenticate(self, username: str, token: str) -> bool:
        raise NotImplementedError

    def get_user(self, username: str):
        raise NotImplementedError

    def register(
        self,
        username: str,
        password: str,
        email: Optional[str] = None,
        address: Optional[str] = None
    ) -> None:
        raise NotImplementedError

    def _remove_user_record(self, username: str) -> None:
        with open(self.save_file_name, "r") as user_file:
            remaining_records = [
                line for line in user_file
                if line.strip().split(" ")[0].replace("$", " ") != username
            ]

        with open(self.save_file_name, "w") as user_file:
            user_file.writelines(remaining_records)

    def edit_profile(
        self,
        username: str,
        email: Optional[str] = None,
        address: Optional[str] = None,
        token: Optional[str] = None
    ) -> None:
        self.authenticate(username, token)

        user = self.get_user(username)
        user.update_profile(email, address)

        self._remove_user_record(username)
        self.register(user.username, user.password, user.email, user.address)

    def get_profile(self, username: str, token: Optional[str] = None) -> Dict[str, Optional[str]]:
        self.authenticate(username, token)
        return self.get_user(username).get_profile()
