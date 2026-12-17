import random
import string

class StringGenerator:
    @staticmethod
    def random_string(length):
        chars = string.ascii_letters + string.digits
        return ''.join(random.choice(chars) for _ in range(length))
