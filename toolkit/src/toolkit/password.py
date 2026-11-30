
from .imports import Fore, Style
from .inputs import Inputs


class Passwords:

    @staticmethod
    def create_password(
        txt: str = 'Enter your password: ',
        min_length: int = 0,
        max_length: int | None = None,
        allow_empty: bool = False,
        confirm: bool = False,
        require_lowercase: bool = False,
        require_uppercase: bool = False,
        confirm_text: str | None = 'Confirm Password: '
    ) -> str:

        # Validate configuration
        if min_length < 0:
            raise ValueError("min_length cannot be negative")

        if max_length is not None and max_length < 0:
            raise ValueError("max_length cannot be negative")

        if max_length is not None and min_length > max_length:
            raise ValueError("min_length cannot exceed max_length")

        if confirm and confirm_text is None:
            raise ValueError("confirm_text cannot be None when confirm is enabled")

        while True:
            value = Inputs.password(txt, allow_empty=allow_empty)

            # Empty password validation
            if value == "":
                if allow_empty:
                    return value

                print(f'{Fore.RED}Error: password cannot be empty{Style.RESET_ALL}')
                continue

            # Length validation
            if len(value) < min_length:
                print(f'{Fore.RED}Error: minimum characters = {min_length}{Style.RESET_ALL}')
                continue

            if max_length is not None and len(value) > max_length:
                print(f'{Fore.RED}Error: maximum characters = {max_length}{Style.RESET_ALL}')
                continue

            # Character validation
            if require_lowercase and not any(c.islower() for c in value):
                print(f'{Fore.RED}Error: lowercase characters are obligatory{Style.RESET_ALL}')
                continue

            if require_uppercase and not any(c.isupper() for c in value):
                print(f'{Fore.RED}Error: uppercase characters are obligatory{Style.RESET_ALL}')
                continue

            # Password confirmation
            if confirm:
                comprobation = Inputs.password(str(confirm_text))

                if comprobation != value:
                    print(f'{Fore.RED}Error: passwords are not equal{Style.RESET_ALL}')
                    continue

            return value

    @staticmethod
    def strong() -> str:
        return Passwords.create_password(
            min_length=12,
            allow_empty=False,
            confirm=True,
            require_lowercase=True,
            require_uppercase=True
        )

    @staticmethod
    def medium() -> str:
        return Passwords.create_password(
            min_length=8,
            allow_empty=False,
            confirm=True,
            require_uppercase=True
        )

    @staticmethod
    def insecure() -> str:
        return Passwords.create_password(
            min_length=0,
            allow_empty=True,
            confirm=False
        )
