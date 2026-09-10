from typing import Any, Literal

class FloatRGB:
    """'Base' color class, colors will all be converted to and from this"""
    red: float
    green: float
    blue: float
    alpha: float

    def __init__(self, r: float, g: float, b: float, a: float = 1.0):
        self.red = min(float(r), 1.0)
        self.green = min(float(g), 1.0)
        self.blue = min(float(b), 1.0)
        self.alpha = min(float(a), 1.0) 

    def __str__(self) -> str:
        return f"rgb01({self.red}, {self.green}, {self.blue}{f", {self.alpha}" if self.alpha != 1.0 else ""})"
class Converter[T]:
    def __init__(self) -> None:
        raise NotImplementedError

    @staticmethod
    def convert(color: FloatRGB, gamut: Literal["clip", "css4", "none"] = "clip") -> T:
        raise NotImplementedError
    
    @staticmethod
    def convert_back(color: T) -> FloatRGB:
        raise NotImplementedError
    
    @staticmethod
    def identify(color: Any) -> bool:
        raise NotImplementedError
    
class FloatRGBConverter(Converter[FloatRGB]):
    @staticmethod
    def convert(color: FloatRGB, gamut: Literal["clip", "css4", "none"] = "clip") -> FloatRGB:
        return FloatRGB(color.red, color.green, color.blue, color.alpha)
    
    @staticmethod
    def convert_back(color: FloatRGB) -> FloatRGB:
        return FloatRGB(color.red, color.green, color.blue, color.alpha)
    
class RGBColor:
    red: int
    green: int
    blue: int
    alpha: float

    def __init__(self, r: int, g: int, b: int, a: float = 1.0) -> None:
        self.red = min(r, 255)
        self.green = min(g, 255)
        self.blue = min(b, 255)
        self.alpha = min(a, 1.0)

    def __str__(self) -> str:
        if self.alpha != 1.0:
            return f"rgba({self.red}, {self.green}, {self.blue}, {self.alpha})"
        else:
            return f"rgb({self.red}, {self.green}, {self.blue})"
class RGBConverter(Converter[RGBColor]):
    @staticmethod
    def convert(color: FloatRGB, gamut: Literal["clip", "css4", "none"] = "clip") -> RGBColor:
        return RGBColor(
            round(color.red * 255),
            round(color.green * 255),
            round(color.blue * 255),
            color.alpha
        )
    
    @staticmethod
    def convert_back(color: RGBColor) -> FloatRGB:
        return FloatRGB(
            color.red/255,
            color.green/255,
            color.blue/255,
            color.alpha
        )
    
class HexadecimalColor:
    red: int
    green: int
    blue: int
    alpha: int

    def __init__(self, r: int, g: int, b: int, a: int = 255) -> None:
        self.red = min(r, 0xFF)
        self.green = min(g, 0xFF)
        self.blue = min(b, 0xFF)
        self.alpha = min(a, 0xFF)

    def __str__(self) -> str:
        if self.alpha != 0xFF:
            return f"#{self.red:02X}{self.green:02X}{self.blue:02X}{self.alpha:02X}"
        else:
            return f"#{self.red:02X}{self.green:02X}{self.blue:02X}"
class HexadecimalConverter(Converter[HexadecimalColor]):
    @staticmethod
    def convert(color: FloatRGB, gamut: Literal["clip", "css4", "none"] = "clip") -> HexadecimalColor:
        return HexadecimalColor(
            round(color.red * 0xFF),
            round(color.green * 0xFF),
            round(color.blue * 0xFF),
            round(color.alpha * 0xFF)
        )

    @staticmethod
    def convert_back(color: HexadecimalColor) -> FloatRGB:
        return FloatRGB(
            color.red/0xFF,
            color.green/0xFF,
            color.blue/0xFF,
            color.alpha/0xFF
        )
    
class HSLColor:
    hue: int
    saturation: float
    lightness: float
    alpha: float

    def __init__(self, h: int, s: float, l: float, a: float = 1.0) -> None:
        self.hue = min(360, int(h))
        self.saturation = min(1.0, float(s))
        self.lightness = min(1.0, float(l))
        self.alpha = min(1.0, float(a))

    def __str__(self) -> str:
        if self.alpha != 1.0:
            return f"hsla({self.hue} {round(self.saturation*100)}% {round(self.lightness*100)}% {self.alpha})"
        else:
            return f"hsl({self.hue} {round(self.saturation*100)}% {round(self.lightness*100)}%)"
class HSLConverter(Converter[HSLColor]):
    @staticmethod
    def convert(color: FloatRGB, gamut: Literal["clip", "css4", "none"] = "clip") -> HSLColor:
        r = color.red
        g = color.green
        b = color.blue

        hmax = max(r, g, b)
        hmin = min(r, g, b)
        delta = hmax - hmin

        l = (hmax + hmin) / 2

        if delta == 0:
            h = 0
            s = 0
        else:
            s = delta / (1 - abs(2*l - 1))

            if hmax == r:
                h = 60 * (((g - b) / delta) % 6)
            elif hmax == g:
                h = 60 * (((b - r) / delta) + 2)
            else:
                h = 60 * (((r - g) / delta) + 4)

        return HSLColor(
            round(h),
            s,
            l,
            color.alpha
        )
    
    @staticmethod
    def convert_back(color: HSLColor) -> FloatRGB:
        chroma = (1-abs(2*color.lightness - 1))*color.saturation
        x = chroma * (1-abs( ((color.hue/60)%2) - 1 ))

        rp = 0
        gp = 0
        bp = 0

        if 0 <= color.hue and color.hue < 60:
            rp = chroma
            gp = x
            bp = 0
        elif 60 <= color.hue and color.hue < 120:
            rp = x
            gp = chroma
            bp = 0
        elif 120 <= color.hue and color.hue < 180:
            rp = 0
            gp = chroma
            bp = x
        elif 180 <= color.hue and color.hue < 240:
            rp = 0
            gp = x
            bp = chroma
        elif 240 <= color.hue and color.hue < 300:
            rp = x
            gp = 0
            bp = chroma
        else:
            rp = chroma
            gp = 0
            bp = x

        mfac = color.lightness - chroma/2

        rgb = RGBColor(
            round((rp+mfac)*255),
            round((gp+mfac)*255),
            round((bp+mfac)*255),
            color.alpha
        )

        return RGBConverter.convert_back(rgb)
