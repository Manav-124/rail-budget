"""Calculate cascaded regulator input current and conversion losses."""
import argparse
import json
import math
from pathlib import Path


def positive(*values):
    if any(x <= 0 for x in values):
        raise ValueError("positive values required")


def analyze(input_v, load_a, stages):
    positive(input_v, load_a)
    if not stages:
        raise ValueError("missing stages")
    power = stages[-1][0] * load_a
    output = power
    losses = []
    for volts, efficiency in reversed(stages):
        positive(volts, efficiency)
        if efficiency > 1:
            raise ValueError("efficiency exceeds one")
        losses.append(power / efficiency - power)
        power /= efficiency
    return dict(input_a=power/input_v, output_w=output,
                losses_w=losses[::-1], efficiency_pct=100*output/power)


EXAMPLE = {"input_v":12,"load_a":1,"stages":[[5,0.9],[3.3,0.85]]}


def self_test():
    result = analyze(**EXAMPLE)
    if result["output_w"] != 3.3:
        raise AssertionError(result)
    try:
        analyze(**{**EXAMPLE, **{"stages":[[5,1.2]]}})
    except ValueError:
        print("PASS: reference case and invalid input")
        return
    raise AssertionError("invalid input accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", nargs="?", type=Path)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        self_test()
    else:
        try:
            data = json.loads(args.capture.read_text()) if args.capture else EXAMPLE
            print(json.dumps(analyze(**data), indent=2, allow_nan=False))
        except (ValueError, TypeError, OSError, ArithmeticError, IndexError, KeyError) as error:
            parser.error(str(error))
