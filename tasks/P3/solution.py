class DecodeError(ValueError):
    def __init__(self, code, offset):
        super().__init__(code, offset)
        self.code, self.offset = code, offset


class Decoder:
    def feed(self, data: bytes) -> list[list[str]]:
        raise NotImplementedError

    def finish(self) -> list[list[str]]:
        raise NotImplementedError

    def snapshot(self):
        raise NotImplementedError

    @classmethod
    def restore(cls, state):
        raise NotImplementedError
