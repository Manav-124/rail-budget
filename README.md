# rail-budget

Calculate cascaded regulator input current and conversion losses.

## Run locally

Python 3.10+ · standard library only. Run these commands from this folder.

```sh
python3 lab.py
python3 lab.py --test
```

## Try a different input

Save this synthetic example as `capture.json`, change a value and run `python3 lab.py capture.json`.

```json
{
  "input_v": 12,
  "load_a": 1,
  "stages": [
    [
      5,
      0.9
    ],
    [
      3.3,
      0.85
    ]
  ]
}
```

## Reference output

```json
{
  "input_a": 0.35947712418300654,
  "output_w": 3.3,
  "losses_w": [
    0.43137254901960764,
    0.5823529411764707
  ],
  "efficiency_pct": 76.5
}
```

Stages are [output volts, fractional efficiency] from source to load. Assumes a single final load and constant efficiencies. Intermediate voltages identify rails only.

[Read the implementation and checks](lab.py) · [Portfolio](https://github.com/Manav-124)

AI-assisted software demo with synthetic inputs. No hardware measurements were used.
