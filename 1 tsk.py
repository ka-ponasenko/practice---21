class AirConditioning:
    """Class for household air conditioners.
    
    Attributes:
        __status (bool): Current state of air conditioner (True = on, False = off).
        __temperature (int | None): Current temperature in Celsius, None if turned off.
    """
    
    def __init__(self) -> None:
        """Initialize air conditioner.
        
        Attributes:
            __status: Set to False (off state).
            __temperature: Set to None (no temperature when off).
        """
        self.__status: bool = False
        self.__temperature: int | None = None
    
    @property
    def status(self) -> bool:
        """Getter for status property.
        
        Returns:
            bool: Current status (True = on, False = off).
        """
        return self.__status
    
    @status.setter
    def status(self, value: bool) -> None:
        """Setter for status - prohibits direct modification.
        
        Args:
            value (bool): Status value to set (ignored).
        """
        pass
    
    @property
    def temperature(self) -> int | None:
        """Getter for temperature property.
        
        Returns:
            int | None: Current temperature in Celsius, None if turned off.
        """
        return self.__temperature
    
    @temperature.setter
    def temperature(self, value: int) -> None:
        """Setter for temperature - prohibits direct modification.
        
        Args:
            value (int): Temperature value to set (ignored).
        """
        pass
    
    def switch_on(self) -> None:
        """Turn on the air conditioner.
        
        Sets status to True and temperature to 18°C.
        """
        self.__status = True
        self.__temperature = 18
    
    def switch_off(self) -> None:
        """Turn off the air conditioner.
        
        Sets status to False and temperature to None.
        """
        self.__status = False
        self.__temperature = None
    
    def reset(self) -> None:
        """Reset temperature to 18°C.
        
        Only works when air conditioner is turned on.
        Does nothing if air conditioner is off.
        """
        if self.__status:
            self.__temperature = 18
    
    def get_temperature(self) -> int | None:
        """Return current temperature.
        
        Returns:
            int | None: Current temperature in Celsius, None if turned off.
        """
        return self.__temperature
    
    def raise_temperature(self) -> None:
        """Increase temperature by 1 degree.
        
        Only works when air conditioner is on.
        Maximum temperature is 43°C.
        """
        if self.__status and self.__temperature is not None and self.__temperature < 43:
            self.__temperature += 1
    
    def lower_temperature(self) -> None:
        """Decrease temperature by 1 degree.
        
        Only works when air conditioner is on.
        Minimum temperature is 0°C.
        """
        if self.__status and self.__temperature is not None and self.__temperature > 0:
            self.__temperature -= 1
    
    def __str__(self) -> str:
        """Return string representation of the air conditioner.
        
        Returns:
            str: Formatted string with status and temperature information.
        """
        if self.__status:
            return f"Кондиционер включен. Температурный режим: {self.__temperature} градусов."
        return "Кондиционер выключен."


if __name__ == "__main__":
    conditioning = AirConditioning()
    print(conditioning)
    print(conditioning.temperature)
    print(conditioning.status)
    conditioning.status = True
    print(conditioning)
    print(conditioning.status)
    conditioning.temperature = 20
    print(conditioning.temperature)
    conditioning.reset()
    print(conditioning)
    print(conditioning.get_temperature())
    conditioning.raise_temperature()
    print(conditioning.get_temperature())
    conditioning.lower_temperature()
    print(conditioning.get_temperature())
    conditioning.switch_on()
    print(conditioning)
    print(conditioning.get_temperature())
    print(conditioning.temperature)
    conditioning.temperature = 30
    print(conditioning.temperature)
    conditioning.status = False
    print(conditioning)
    for _ in range(16):
        conditioning.lower_temperature()
    print(conditioning.get_temperature())
    for _ in range(5):
        conditioning.lower_temperature()
    print(conditioning.get_temperature())
    for _ in range(40):
        conditioning.raise_temperature()
    print(conditioning)
    for _ in range(5):
        conditioning.raise_temperature()
    print(conditioning)
    conditioning.switch_off()
    print(conditioning)