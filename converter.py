"""Simple unit converter used in TP2 (exercises 2 and 3)."""


def km_vers_m(km):
    """Convert kilometres to metres."""
    return km * 1000

def m_vers_cm(m):
    """Convert metres to centimeters."""
    return m * 100

def m_vers_km(m):
    """Convert metres to kilometres."""
    return m / 1000


def celsius_vers_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print("2.5 km =", km_vers_m(2.5), "m")
    print("15 m =", m_vers_cm(15), "cm")
    print("1200 m =", m_vers_km(1200), "km")
    print("20 °C =", celsius_vers_fahrenheit(20), "°F")
