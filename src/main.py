from converters import *
from argparse import ArgumentParser

converter_reg: dict[str, type[Converter]] = {
    "rgb01": FloatRGBConverter,
    "rgb": RGBConverter,
    "hex": HexadecimalConverter,
    "hsl": HSLConverter
}

def main() -> None:
    parser = ArgumentParser()
    parser.add_argument("--from", "-f", dest="cfrom", required=True)
    parser.add_argument("--to", "-t", dest="cto", required=True)

    args = parser.parse_args()

    cfrom = args.cfrom
    cto = args.cto

    if cfrom not in converter_reg:
        print(f"No known converter for format '{cfrom}'")
        return
    if cto not in converter_reg:
        print(f"No known converter for format '{cto}'")
        return
    
    og_conv = converter_reg[cfrom]

if __name__ == "__main__":
    main()