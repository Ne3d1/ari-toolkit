
from .imports import Fore, Style, getpass

class Inputs:

    @staticmethod
    def integer(text: str, error_code: int | None = None) -> int:
        while True:
            try:
                return int(input(text))
            except ValueError:
                if error_code is not None:
                    print(f'{Fore.RED}Error {error_code}: invalid entry{Style.RESET_ALL}')
                else:
                    print(f'{Fore.RED}Error: invalid entry{Style.RESET_ALL}')

    @staticmethod
    def decimal(text: str, error_code: int | None = None) -> float:
        while True:
            try:
                return float(input(text))
            except ValueError:
                if error_code is not None:
                    print(f'{Fore.RED}Error {error_code}: invalid entry{Style.RESET_ALL}')
                else:
                    print(f'{Fore.RED}Error: invalid entry{Style.RESET_ALL}')

    @staticmethod
    def password(
        text: str,
        error_code: int | None = None,
        allow_empty: bool = False
    ) -> str:
        while True:
            value = getpass(text)

            if allow_empty or value.strip():
                return value

            if error_code is not None:
                print(f'{Fore.RED}Error {error_code}: password cannot be empty{Style.RESET_ALL}')
            else:
                print(f'{Fore.RED}Error: password cannot be empty{Style.RESET_ALL}')
