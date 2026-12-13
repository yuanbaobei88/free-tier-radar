# free-tier-radar

A small, dependency-free Python tool that tracks free tiers of cloud and hosting providers and checks whether their official pages are still reachable.

## Why

Free tiers change quietly: quotas shrink, card requirements appear, regions close. This project keeps a curated JSON list of providers and a checker that pings each official page and reports status and response time, so changes are easy to spot.

## Usage

```bash
python3 radar.py            # check all providers
python3 radar.py --json     # machine-readable output
```

## Data

`providers.json` lists each provider with its free quota, card requirement, and official URL. Contributions welcome: edit the JSON and open a pull request with a source link.

## License

MIT
