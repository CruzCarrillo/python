class Television:
    MIN_VOLUME: int = 0
    MAX_VOLUME: int = 2
    MIN_CHANNEL: int = 0
    MAX_CHANNEL: int = 3

    def __init__(self) -> None:
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = Television.MIN_VOLUME
        self.__channel: int = Television.MIN_CHANNEL
        self.__saved_volume: int = Television.MIN_VOLUME

    def power(self) -> None:
        """
        Method used to turn TV power on/off.
        """
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Method used to mute TV.
        """
        if self.__status:
            if not self.__muted:
                self.__muted = True
                self.__saved_volume = self.__volume
                self.__volume = Television.MIN_VOLUME
            else:
                self.__muted = False
                self.__volume = self.__saved_volume

    def channel_up(self) -> None:
        """
        Method used to increase TV channel.
        """
        if self.__status:
            if self.__channel == Television.MAX_CHANNEL:
                self.__channel = Television.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Method used to decrease TV channel.
        """
        if self.__status:
            if self.__channel == Television.MIN_CHANNEL:
                self.__channel = Television.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Method used to increase TV volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__saved_volume
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Method used to decrease TV volume.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False
                self.__volume = self.__saved_volume
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Method used to show the TV status.
        :return: TV status.
        """
        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {self.__volume}"
