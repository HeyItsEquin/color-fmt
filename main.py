class InvalidHexColor(Exception):
    def __init__(self, msg: str) -> None:
        super().__init__(f"Invalid Hexadecimal color: {msg}")

class RGBColor:
    red: int
    green: int
    blue: int
    alpha: float

    def __init__(self, r: int, g: int, b: int, a: float) -> None:
        self.red = r
        self.green = g
        self.blue = b
        self.alpha = min(1.0, a)

LEN_HEX_STR: int = 6
MAXLEN_HEX_STR: int = 8

def hex_to_rgb(clr: str) -> RGBColor:
    clr = clr.removeprefix('#')
    if len(clr) < LEN_HEX_STR or len(clr) > MAXLEN_HEX_STR:
        raise InvalidHexColor(f"Invalid length. Expected {LEN_HEX_STR}<=len<={MAXLEN_HEX_STR}, got len={len(clr)}")
    # Extract color channels
    red = clr[0:2]
    green = clr[2:4]
    blue = clr[4:6]
    if len(clr) == 8:
        alpha = clr[6:8]
    else:
        alpha = "ff"
    try:
        vred = int(red, 16)
        vgreen = int(green, 16)
        vblue = int(blue, 16)
        alpha_val = int(alpha, 16)

        valpha = (255 / alpha_val)
    except ValueError as e:
        raise InvalidHexColor(f"Failed to parse RGB channels: {e}")

    return RGBColor(vred,vgreen,vblue,valpha)

def main() -> None:
    color = input("Hex > ")
    rgb = hex_to_rgb(color)
    print(f"rgb({rgb.red}, {rgb.green}, {rgb.blue})")

if __name__ == "__main__":
    main()
