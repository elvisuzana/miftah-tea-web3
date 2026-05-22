import re

class Web3Helper:
    @staticmethod
    def is_valid_ethereum_address(address: str) -> bool:
        """Memvalidasi apakah format alamat Ethereum (Evm) benar."""
        if not address.startswith("0x"):
            return False
        return bool(re.match(r"^0x[a-fA-F0-9]{40}$", address))

    @staticmethod
    def obfuscate_wallet(address: str) -> str:
        """Menyembunyikan bagian tengah wallet untuk keamanan tampilan UI (0x123...abc1)"""
        if len(address) < 10:
            return address
        return f"{address[:5]}...{address[-4:]}"

    @staticmethod
    def calculate_min_gas(gas_limit: int, base_fee_gwei: float) -> float:
        """Menghitung estimasi biaya gas minimum dalam satuan ETH."""
        gwei_total = gas_limit * base_fee_gwei
        return gwei_total / 10**9
